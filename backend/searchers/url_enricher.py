"""
For curated DB companies missing a source URL, finds the best article
from trusted Indian/global startup news sources via DuckDuckGo.
Runs in parallel and is best-effort (failures are silent).
"""
import asyncio
import urllib.parse
import httpx
from bs4 import BeautifulSoup
from models import DeadCompany

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36",
}

PRIORITY_DOMAINS = [
    "inc42.com", "entrackr.com", "yourstory.com",
    "techcrunch.com", "failory.com", "economictimes.indiatimes.com",
    "livemint.com", "business-standard.com",
]


async def _find_article_url(company_name: str, is_india: bool) -> str | None:
    geo = "India" if is_india else ""
    query = f'"{company_name}" {geo} startup shutdown OR "shut down" OR "closed down" OR failed'
    encoded = urllib.parse.quote_plus(query)
    url = f"https://html.duckduckgo.com/html/?q={encoded}"

    try:
        async with httpx.AsyncClient(timeout=10, headers=HEADERS, follow_redirects=True) as client:
            resp = await client.get(url)
            resp.raise_for_status()
    except Exception:
        return None

    soup = BeautifulSoup(resp.text, "lxml")
    found_urls: list[str] = []

    for r in soup.select(".result")[:8]:
        link_tag = r.select_one("a.result__a")
        href = link_tag.get("href", "") if link_tag else ""
        if "uddg=" in href:
            href = urllib.parse.unquote(href.split("uddg=")[-1].split("&")[0])
        if href.startswith("http"):
            found_urls.append(href)

    # Prefer priority domains
    for domain in PRIORITY_DOMAINS:
        for u in found_urls:
            if domain in u:
                return u

    return found_urls[0] if found_urls else None


async def enrich_urls(companies: list[DeadCompany]) -> list[DeadCompany]:
    """
    For each company without a URL, find its best source article.
    Only runs for curated DB entries (most trusted, most worth linking).
    """
    to_enrich = [
        c for c in companies
        if not c.url and c.source in ("india_db", "global_db")
    ]

    if not to_enrich:
        return companies

    # Run lookups in parallel, cap at 10 to avoid hammering DDG
    async def enrich_one(company: DeadCompany) -> None:
        is_india = company.source == "india_db"
        url = await _find_article_url(company.name, is_india)
        if url:
            company.url = url

    await asyncio.gather(*[enrich_one(c) for c in to_enrich[:10]], return_exceptions=True)
    return companies
