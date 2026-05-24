"""
Finds defunct companies via Wikipedia full-text search + Wikidata property lookup.
Step 1: Wikipedia search for "defunct {idea}" → article titles
Step 2: Batch-fetch Wikidata entities for those articles → filter by P576 or description
Free, no API key, human-verified data.
"""
import re
import httpx
from models import DeadCompany

WP_API = "https://en.wikipedia.org/w/api.php"
WD_API = "https://www.wikidata.org/w/api.php"
HEADERS = {"User-Agent": "StartupObituaries/1.0 (research tool)", "Accept": "application/json"}

STOP = {
    "app", "apps", "startup", "startups", "platform", "service", "services",
    "india", "indian", "for", "the", "and", "with", "based", "online", "mobile",
}

PERSON_SIGNALS = {"politician", "senator", "congressman", "representative", "businessman",
                  "entrepreneur", "investor", "author", "journalist", "ceo", "founder",
                  "activist", "lawyer", "attorney"}
NON_COMPANY_SIGNALS = {"list article", "public blockchain", "programming language",
                       "open-source", "open source", "protocol", "decentralized network",
                       "virtual event", "virtual concert", "music event"}
DEFUNCT_SIGNALS = {"defunct", "bankrupt", "closed", "dissolved", "former", "failed",
                   "shut down", "shutdown", "wound up", "liquidated", "collapsed"}
COMPANY_SIGNALS = {"company", "corporation", "startup", "exchange", "platform",
                   "firm", "inc.", "ltd", "llc", "enterprise", "bank", "fund",
                   "marketplace", "service", "network", "app", "business"}


def _keywords(idea: str) -> list[str]:
    return [w for w in idea.lower().split() if len(w) > 2 and w not in STOP] or [idea[:20]]


def _is_company_desc(desc: str) -> bool:
    low = desc.lower()
    if any(s in low for s in PERSON_SIGNALS):
        return False
    if any(s in low for s in NON_COMPANY_SIGNALS):
        return False
    # Must have at least one positive company signal
    return any(s in low for s in COMPANY_SIGNALS)


def _is_defunct_desc(desc: str) -> bool:
    return any(s in desc.lower() for s in DEFUNCT_SIGNALS)


def _year(time_str: str) -> str | None:
    try:
        return time_str.lstrip("+").split("-")[0] if time_str else None
    except Exception:
        return None


def _claim_year(claims: dict, prop: str) -> str | None:
    vals = claims.get(prop, [])
    if not vals:
        return None
    t = vals[0].get("mainsnak", {}).get("datavalue", {}).get("value", {})
    return _year(t.get("time", "") if isinstance(t, dict) else "")


def _claim_url(claims: dict, prop: str = "P856") -> str | None:
    vals = claims.get(prop, [])
    if not vals:
        return None
    v = vals[0].get("mainsnak", {}).get("datavalue", {}).get("value", "")
    return v if isinstance(v, str) and v.startswith("http") else None


def _clean_title(title: str) -> str:
    """Strip Wikipedia disambiguation suffixes like '(cryptocurrency exchange)'."""
    return re.sub(r"\s*\(.*\)$", "", title).strip()


async def search_wikidata(idea: str) -> list[DeadCompany]:
    kws = _keywords(idea)
    search_str = " ".join(kws[:3])

    try:
        async with httpx.AsyncClient(timeout=20, headers=HEADERS) as client:
            # Step 1: Wikipedia full-text search for "defunct {idea}"
            resp = await client.get(WP_API, params={
                "action": "query",
                "list": "search",
                "srsearch": f"defunct {search_str}",
                "srnamespace": "0",
                "srlimit": "20",
                "srprop": "",
                "format": "json",
            })
            resp.raise_for_status()
            articles = resp.json().get("query", {}).get("search", [])
            if not articles:
                return []

            titles = [a["title"] for a in articles[:15]]

            # Step 2: batch-fetch Wikidata entities by Wikipedia article title
            # Include sitelinks so we can recover the clean article title per entity
            resp2 = await client.get(WD_API, params={
                "action": "wbgetentities",
                "sites": "enwiki",
                "titles": "|".join(titles),
                "props": "claims|descriptions|sitelinks",
                "languages": "en",
                "format": "json",
            })
            resp2.raise_for_status()
            entities = resp2.json().get("entities", {})
    except Exception:
        return []

    results: list[DeadCompany] = []
    seen_desc: set[str] = set()

    for qid, entity in entities.items():
        if qid.startswith("-"):
            continue
        desc = entity.get("descriptions", {}).get("en", {}).get("value", "")
        if not desc:
            continue
        if not _is_company_desc(desc):
            continue

        claims = entity.get("claims", {})
        died = _claim_year(claims, "P576")
        founded = _claim_year(claims, "P571")
        url = _claim_url(claims, "P856")

        if not died and not _is_defunct_desc(desc):
            continue
        if died and int(died) < 2000:
            continue

        key = desc[:40].lower()
        if key in seen_desc:
            continue
        seen_desc.add(key)

        # Get company name from the Wikipedia article title (via sitelinks)
        wp_title = entity.get("sitelinks", {}).get("enwiki", {}).get("title", "")
        name = _clean_title(wp_title) if wp_title else qid

        results.append(DeadCompany(
            name=name,
            founded=founded,
            died=died,
            source="wikidata",
            raw_description=desc,
            summary=desc,
            url=url,
        ))

    return results
