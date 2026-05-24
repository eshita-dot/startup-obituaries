"""
Searches Inc42 (India's primary startup news site) for shutdown coverage.
Uses DDG site: search, then fetches each article for accurate extraction.
"""
import json
import os
import urllib.parse
import httpx
from bs4 import BeautifulSoup
import anthropic
from models import DeadCompany

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}


def _get_claude_client():
    key = os.getenv("ANTHROPIC_API_KEY", "")
    if not key or key.startswith("your-key"):
        return None
    return anthropic.Anthropic(api_key=key)


async def _ddg_site_search(query: str, site: str, max_results: int = 8) -> list[dict]:
    full_query = f"{query} site:{site}"
    encoded = urllib.parse.quote_plus(full_query)
    url = f"https://html.duckduckgo.com/html/?q={encoded}"
    try:
        async with httpx.AsyncClient(timeout=15, headers=HEADERS, follow_redirects=True) as client:
            resp = await client.get(url)
            resp.raise_for_status()
    except Exception:
        return []

    soup = BeautifulSoup(resp.text, "lxml")
    results = []
    for r in soup.select(".result")[:max_results]:
        title_tag   = r.select_one(".result__a")
        snippet_tag = r.select_one(".result__snippet")
        link_tag    = r.select_one("a.result__a")
        href = link_tag.get("href", "") if link_tag else ""
        if "uddg=" in href:
            href = urllib.parse.unquote(href.split("uddg=")[-1].split("&")[0])
        results.append({
            "title":   title_tag.get_text(strip=True) if title_tag else "",
            "snippet": snippet_tag.get_text(strip=True) if snippet_tag else "",
            "url":     href,
        })
    return results


async def _fetch_article(url: str) -> str:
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


def _extract_companies_from_article(text: str, url: str, idea: str, client) -> list[dict]:
    """Extract company data from a single Inc42 article."""
    if not text or not client:
        return []

    prompt = f"""This is an Inc42 article about Indian startup failures. User searched for: "{idea}"

Article text:
{text[:3000]}

Extract Indian companies that shut down whose PRIMARY business was "{idea}".
Return JSON array:
[{{
  "name": "Company Name",
  "founded": "year or null",
  "died": "year or null",
  "funding_raised": "e.g. $5M or null",
  "summary": "1-2 sentences from the article on why it failed"
}}]

Return [] if no matching companies. Base summary strictly on article text, do not invent."""

    try:
        resp = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=500,
            messages=[{"role": "user", "content": prompt}]
        )
        text_out = resp.content[0].text.strip().lstrip("```json").lstrip("```").rstrip("```")
        return json.loads(text_out)
    except Exception:
        return []


async def search_inc42(idea: str) -> list[DeadCompany]:
    client = _get_claude_client()

    # Search multiple India-focused sources
    sources = [
        ("inc42.com",   f"{idea} startup India shut down closed failed"),
        ("entrackr.com", f"{idea} startup India shut down"),
        ("yourstory.com", f"{idea} startup India failed closed"),
    ]

    seen_urls: set[str] = set()
    all_articles: list[tuple[str, str]] = []  # (url, text)

    for site, query in sources:
        results = await _ddg_site_search(query, site, max_results=5)
        for r in results:
            url = r.get("url", "")
            if not url or url in seen_urls:
                continue
            seen_urls.add(url)
            text = await _fetch_article(url)
            if len(text) > 300:
                all_articles.append((url, text))

    if not all_articles:
        return []

    companies: list[DeadCompany] = []
    seen_names: set[str] = set()

    for url, text in all_articles[:6]:
        extracted = _extract_companies_from_article(text, url, idea, client)
        for item in extracted:
            name = item.get("name", "").strip()
            if not name or name in seen_names:
                continue
            seen_names.add(name)
            companies.append(DeadCompany(
                name=name,
                founded=item.get("founded") or None,
                died=item.get("died") or None,
                funding_raised=item.get("funding_raised") or None,
                source="inc42",
                raw_description=item.get("summary", ""),
                summary=item.get("summary", ""),
                url=url,
            ))

    return companies
