import os
import json
import urllib.parse
import httpx
from bs4 import BeautifulSoup
import anthropic
from models import DeadCompany

SERPAPI_KEY = os.getenv("SERPAPI_KEY", "")
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

# Sources ranked by reliability for startup failure coverage
PRIORITY_DOMAINS = [
    "inc42.com", "entrackr.com", "yourstory.com",
    "techcrunch.com", "failory.com", "economictimes.indiatimes.com",
]


def _get_claude_client():
    key = os.getenv("ANTHROPIC_API_KEY", "")
    if not key or key.startswith("your-key"):
        return None
    return anthropic.Anthropic(api_key=key)


async def _ddg_search(query: str, max_results: int = 10) -> list[dict]:
    """Returns list of {title, snippet, url} from DuckDuckGo."""
    encoded = urllib.parse.quote_plus(query)
    url = f"https://html.duckduckgo.com/html/?q={encoded}"
    try:
        async with httpx.AsyncClient(timeout=20, headers=HEADERS, follow_redirects=True) as client:
            resp = await client.get(url)
            resp.raise_for_status()
    except Exception:
        return []

    soup = BeautifulSoup(resp.text, "lxml")
    results = []
    for r in soup.select(".result")[:max_results]:
        title_tag  = r.select_one(".result__a")
        snippet_tag = r.select_one(".result__snippet")
        link_tag   = r.select_one("a.result__a")
        href = link_tag.get("href", "") if link_tag else ""
        if "uddg=" in href:
            href = urllib.parse.unquote(href.split("uddg=")[-1].split("&")[0])
        results.append({
            "title":   title_tag.get_text(strip=True) if title_tag else "",
            "snippet": snippet_tag.get_text(strip=True) if snippet_tag else "",
            "url":     href,
        })
    return results


async def _serpapi_search(query: str) -> list[dict]:
    params = {"q": query, "api_key": SERPAPI_KEY, "engine": "google", "num": 10}
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            resp = await client.get("https://serpapi.com/search", params=params)
            resp.raise_for_status()
            data = resp.json()
    except Exception:
        return []
    return [
        {"title": r.get("title",""), "snippet": r.get("snippet",""), "url": r.get("link","")}
        for r in data.get("organic_results", [])
    ]


async def _fetch_article(url: str) -> str:
    """Fetch readable text from an article URL. Returns '' on failure."""
    if not url or not url.startswith("http"):
        return ""
    try:
        async with httpx.AsyncClient(timeout=12, headers=HEADERS, follow_redirects=True) as client:
            resp = await client.get(url)
            resp.raise_for_status()
            if "text/html" not in resp.headers.get("content-type", ""):
                return ""
    except Exception:
        return ""

    soup = BeautifulSoup(resp.text, "lxml")
    for tag in soup(["script", "style", "nav", "footer", "header", "aside", "form"]):
        tag.decompose()
    article = soup.select_one("article, .article-body, .post-content, .entry-content, main")
    text = (article or soup.body or soup).get_text(" ", strip=True)
    return text[:4000]


def _best_url(results: list[dict]) -> str:
    """Return the first result from a priority domain, or the first result overall."""
    for domain in PRIORITY_DOMAINS:
        for r in results:
            if domain in r.get("url", ""):
                return r["url"]
    return results[0]["url"] if results else ""


def _extract_companies_from_snippets(snippets: list[str], idea: str, client) -> list[dict]:
    """First pass: extract company names that are explicitly mentioned as shut down in snippets."""
    if not snippets or not client:
        return []

    combined = "\n".join(f"- {s}" for s in snippets[:12])
    prompt = f"""These are search snippets about "{idea}" startups that shut down.

{combined}

List only companies that are EXPLICITLY stated to have closed, shut down, or failed in the snippets above.
Do NOT invent or guess — only include companies clearly mentioned as defunct.

Return JSON array: [{{"name": "Company Name", "died": "year or null"}}]
Return [] if none clearly mentioned."""

    try:
        resp = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=400,
            messages=[{"role": "user", "content": prompt}]
        )
        text = resp.content[0].text.strip().lstrip("```json").lstrip("```").rstrip("```")
        return json.loads(text)
    except Exception:
        return []


def _extract_from_article(article_text: str, company_name: str, client) -> dict:
    """Second pass: extract verified failure data from a full article about a specific company."""
    if not article_text or not client:
        return {}

    prompt = f"""Read this article and extract factual information about "{company_name}" shutting down.

{article_text[:3500]}

Rules:
- Only include facts explicitly stated in the article above
- Do NOT invent, infer, or guess any details
- If the article is NOT clearly about "{company_name}" shutting down, return {{}}
- If a field is not mentioned in the article, use null

Return JSON:
{{
  "founded": "year or null",
  "died": "year or null",
  "funding_raised": "e.g. $5M or null",
  "summary": "2-3 sentences quoting only facts from this article, or null if insufficient"
}}"""

    try:
        resp = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=300,
            messages=[{"role": "user", "content": prompt}]
        )
        text = resp.content[0].text.strip().lstrip("```json").lstrip("```").rstrip("```")
        data = json.loads(text)
        # Reject if summary is null/empty — article wasn't useful
        if not data.get("summary"):
            return {}
        return data
    except Exception:
        return {}


async def search_web(idea: str) -> list[DeadCompany]:
    search = _serpapi_search if SERPAPI_KEY else _ddg_search

    # Broad queries to find candidates
    india_results  = await search(f"{idea} startup India failed shutdown closed")
    global_results = await search(f"{idea} startup failed shutdown closed")
    all_results = india_results + global_results

    snippets = [f"{r['title']}. {r['snippet']}" for r in all_results]

    client = _get_claude_client()
    candidates = _extract_companies_from_snippets(snippets, idea, client)

    if not candidates:
        return []

    companies: list[DeadCompany] = []

    for candidate in candidates[:8]:
        name = candidate.get("name", "").strip()
        if not name:
            continue

        # Targeted search for this specific company's failure article
        targeted = await search(f'"{name}" startup failed shutdown closed')
        if not targeted:
            targeted = await search(f'"{name}" shut down')

        source_url = _best_url(targeted) if targeted else ""
        article_text = await _fetch_article(source_url) if source_url else ""

        enriched = _extract_from_article(article_text, name, client) if article_text else {}

        # Skip if we couldn't verify the failure from a real article
        if not enriched:
            continue

        companies.append(DeadCompany(
            name=name,
            founded=enriched.get("founded") or None,
            died=enriched.get("died") or candidate.get("died") or None,
            funding_raised=enriched.get("funding_raised") or None,
            source="web",
            raw_description=enriched.get("summary", ""),
            summary=enriched.get("summary", ""),
            url=source_url or None,
        ))

    return companies
