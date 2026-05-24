import asyncio
import re
from models import DeadCompany
from searchers.india_db import search_india_db, INDIA_GRAVEYARD
from searchers.global_db import search_global_db, GLOBAL_GRAVEYARD
from searchers.crunchbase import search_crunchbase
from searchers.inc42 import search_inc42
from searchers.failory import search_failory
from searchers.web_search import search_web
from searchers.article_scraper import deep_search
from searchers.wikidata import search_wikidata
from searchers.url_enricher import enrich_urls


def _normalize_name(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


# Lower = higher priority / richer data
SOURCE_RANK = {
    "india_db":  0,
    "global_db": 1,
    "crunchbase": 2,
    "wikidata":  3,
    "inc42":     4,
    "failory":   5,
    "web":       6,
}

# Build lookup: normalized_name → set of primary tags (for wrong-category filter)
_KNOWN_COMPANY_TAGS: dict[str, set[str]] = {}
for _entry in INDIA_GRAVEYARD + GLOBAL_GRAVEYARD:
    _key = _normalize_name(_entry["name"])
    _KNOWN_COMPANY_TAGS[_key] = set(_entry.get("tags", []))


def _tags_overlap(idea: str, company_tags: set[str]) -> bool:
    stop = {
        "app", "apps", "platform", "startup", "startups", "india", "indian",
        "online", "digital", "mobile", "service", "services", "company",
        "tech", "market", "business", "based", "tool", "software",
    }
    keywords = {w for w in idea.lower().split() if len(w) > 2 and w not in stop}
    return any(kw in tag for kw in keywords for tag in company_tags)


def _is_wrong_category(company: DeadCompany, idea: str) -> bool:
    if company.source in ("india_db", "global_db", "crunchbase", "wikidata"):
        return False
    key = _normalize_name(company.name)
    if key not in _KNOWN_COMPANY_TAGS:
        return False
    return not _tags_overlap(idea, _KNOWN_COMPANY_TAGS[key])


def _merge(existing: DeadCompany, new: DeadCompany) -> DeadCompany:
    merged = existing.model_copy()
    merged.founded = merged.founded or new.founded
    merged.died = merged.died or new.died
    merged.funding_raised = merged.funding_raised or new.funding_raised
    # Prefer a real URL over none
    merged.url = merged.url or new.url
    if not merged.summary and new.summary:
        merged.summary = new.summary
    if not merged.raw_description and new.raw_description:
        merged.raw_description = new.raw_description
    return merged


async def aggregate_search(idea: str) -> list[DeadCompany]:
    # Step 1: curated DBs (instant, no network)
    india_results  = search_india_db(idea)
    global_results = search_global_db(idea)
    curated = list(india_results) + list(global_results)

    # Step 2: external sources — skip heavy web scraping if curated already has coverage
    if len(curated) >= 5:
        # Still query Crunchbase and Wikidata — structured, low hallucination risk
        structured = await asyncio.gather(
            search_crunchbase(idea),
            search_wikidata(idea),
            return_exceptions=True,
        )
        external_results: list[DeadCompany] = []
        for r in structured:
            if isinstance(r, list):
                external_results.extend(r)
    else:
        external = await asyncio.gather(
            search_crunchbase(idea),
            search_wikidata(idea),
            search_inc42(idea),
            search_failory(idea),
            search_web(idea),
            deep_search(idea),
            return_exceptions=True,
        )
        external_results = []
        for r in external:
            if isinstance(r, list):
                external_results.extend(r)

    all_companies = curated + external_results

    # Step 3: remove web results that are known companies in a different category
    all_companies = [c for c in all_companies if not _is_wrong_category(c, idea)]

    # Step 4: deduplicate by normalised name, keeping highest-priority source
    seen: dict[str, DeadCompany] = {}
    for company in all_companies:
        key = _normalize_name(company.name)
        if not key:
            continue
        if key not in seen:
            seen[key] = company
        else:
            existing_rank = SOURCE_RANK.get(seen[key].source, 99)
            new_rank      = SOURCE_RANK.get(company.source,    99)
            if new_rank < existing_rank:
                seen[key] = _merge(company, seen[key])
            else:
                seen[key] = _merge(seen[key], company)

    deduped = list(seen.values())
    deduped.sort(key=lambda c: SOURCE_RANK.get(c.source, 99))
    deduped = deduped[:30]

    # Step 5: enrich curated DB entries that are missing source URLs
    deduped = await enrich_urls(deduped)

    return deduped
