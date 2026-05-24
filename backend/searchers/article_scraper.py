"""
Fetches full article content from search results and uses Claude to extract
every startup company name mentioned as having failed/shut down.
This gives far more companies than snippet-only extraction.
"""
import json
import os
import urllib.parse
import asyncio
import httpx
from bs4 import BeautifulSoup
import anthropic
from models import DeadCompany

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

# Sites that reliably list failed startups
PRIORITY_SITES = [
    "site:inc42.com",
    "site:yourstory.com",
    "site:entrackr.com",
    "site:failory.com",
    "site:techcrunch.com",
]


def _get_claude_client() -> anthropic.Anthropic | None:
    key = os.getenv("ANTHROPIC_API_KEY", "")
    if not key or key.startswith("your-key"):
        return None
    return anthropic.Anthropic(api_key=key)


async def _ddg_search(query: str, max_results: int = 8) -> list[dict]:
    encoded = urllib.parse.quote_plus(query)
    url = f"https://html.duckduckgo.com/html/?q={encoded}"
    try:
        async with httpx.AsyncClient(timeout=15, headers=HEADERS, follow_redirects=True) as client:
            resp = await client.get(url)
            resp.raise_for_status()
    except Exception:
        return []

    soup = BeautifulSoup(resp.text, "lxml")
    results = []
    for result in soup.select(".result")[:max_results]:
        title_tag = result.select_one(".result__a")
        snippet_tag = result.select_one(".result__snippet")
        link_tag = result.select_one("a.result__a")
        href = link_tag.get("href", "") if link_tag else ""
        # DuckDuckGo wraps URLs — extract the real URL
        if "uddg=" in href:
            href = urllib.parse.unquote(href.split("uddg=")[-1].split("&")[0])
        results.append({
            "title": title_tag.get_text(strip=True) if title_tag else "",
            "snippet": snippet_tag.get_text(strip=True) if snippet_tag else "",
            "url": href,
        })
    return results


async def _fetch_article_text(url: str) -> str:
    """Fetch and extract readable text from an article URL."""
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
    # Remove nav, footer, ads
    for tag in soup(["script", "style", "nav", "footer", "header", "aside", "form"]):
        tag.decompose()

    # Prefer article body
    article = soup.select_one("article, .article-body, .post-content, .entry-content, main")
    text = (article or soup.body or soup).get_text(" ", strip=True)
    # Truncate to ~3000 chars to stay within token budget
    return text[:3000]


def _extract_companies_from_text(texts: list[str], idea: str, client: anthropic.Anthropic) -> list[DeadCompany]:
    if not texts:
        return []

    combined = "\n\n---\n\n".join(t for t in texts if t)[:6000]

    prompt = f"""You are extracting failed startups from article text. The user searched for: "{idea}"

STRICT RULE: Only extract companies whose PRIMARY business directly matches "{idea}".
- If the idea is "edtech", only extract companies whose core product was education/learning. Do NOT extract fintech, healthtech, or other companies even if mentioned in the same article.
- If the idea is "food delivery", only extract companies whose core product was food/grocery delivery. Not logistics companies, not payment companies.
- Articles often list many unrelated startups as examples. IGNORE all companies not directly in the "{idea}" space.

Article text:
{combined}

Return JSON array of companies whose PRIMARY business was "{idea}":
[
  {{
    "name": "Company Name",
    "founded": "year or null",
    "died": "year or null",
    "funding_raised": "amount like $5M or null",
    "summary": "one sentence on why it failed"
  }}
]

If no companies directly in the "{idea}" space are mentioned, return [].
Do NOT include companies from adjacent categories. Do NOT invent companies."""

    try:
        resp = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}]
        )
        text = resp.content[0].text.strip()
        if text.startswith("```"):
            text = text.split("```")[1]
            if text.startswith("json"):
                text = text[4:]
        data = json.loads(text)
    except Exception:
        return []

    companies = []
    for item in data:
        name = item.get("name", "").strip()
        if name:
            companies.append(DeadCompany(
                name=name,
                founded=item.get("founded"),
                died=item.get("died"),
                funding_raised=item.get("funding_raised"),
                source="web",
                raw_description=item.get("summary", ""),
                summary=item.get("summary", ""),
            ))
    return companies


async def deep_search(idea: str) -> list[DeadCompany]:
    """
    Runs multiple query variations, fetches full article content from top results,
    and uses Claude to extract every startup mentioned as having failed.
    """
    client = _get_claude_client()
    if not client:
        return []

    # Multiple query variations to maximise recall
    queries = [
        f'"{idea}" startup India failed shut down',
        f'list failed {idea} startups India shutdown',
        f'{idea} startup India closed 2020 2021 2022 2023 2024',
        f'{idea} startup failed shutdown site:inc42.com OR site:yourstory.com OR site:entrackr.com',
        f'failed {idea} startup graveyard list',
    ]

    # Run all DDG searches in parallel
    search_results_list = await asyncio.gather(*[_ddg_search(q, max_results=5) for q in queries])

    # Collect unique URLs, prioritising India-first sources
    seen_urls: set[str] = set()
    priority_urls: list[str] = []
    other_urls: list[str] = []

    for results in search_results_list:
        for r in results:
            url = r.get("url", "")
            if not url or url in seen_urls:
                continue
            seen_urls.add(url)
            if any(domain in url for domain in ["inc42.com", "yourstory.com", "entrackr.com", "failory.com"]):
                priority_urls.append(url)
            else:
                other_urls.append(url)

    # Fetch priority articles first, then others, cap total at 6
    fetch_urls = (priority_urls + other_urls)[:6]

    article_texts = await asyncio.gather(*[_fetch_article_text(u) for u in fetch_urls])
    valid_texts = [t for t in article_texts if len(t) > 200]

    if not valid_texts:
        # Fall back to snippet-only extraction
        all_snippets = []
        for results in search_results_list:
            for r in results:
                snippet = f"{r['title']}. {r['snippet']}"
                if snippet.strip():
                    all_snippets.append(snippet)
        valid_texts = all_snippets[:15]

    return _extract_companies_from_text(valid_texts, idea, client)
