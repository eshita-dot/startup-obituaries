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


async def _search_failory_via_ddg(idea: str) -> list[str]:
    """Search Failory via DuckDuckGo site: operator."""
    query = f"{idea} startup site:failory.com"
    encoded = urllib.parse.quote_plus(query)
    url = f"https://html.duckduckgo.com/html/?q={encoded}"
    try:
        async with httpx.AsyncClient(timeout=15, headers=HEADERS, follow_redirects=True) as client:
            resp = await client.get(url)
            resp.raise_for_status()
    except Exception:
        return []

    soup = BeautifulSoup(resp.text, "lxml")
    snippets = []
    for result in soup.select(".result"):
        title_tag = result.select_one(".result__a")
        snippet_tag = result.select_one(".result__snippet")
        if not title_tag:
            continue
        title = title_tag.get_text(strip=True)
        snippet = snippet_tag.get_text(strip=True) if snippet_tag else ""
        snippets.append(f"{title}. {snippet}")
    return snippets[:8]


def _extract_from_snippets(snippets: list[str], idea: str) -> list[DeadCompany]:
    client = _get_claude_client()
    if not client or not snippets:
        return []

    combined = "\n".join(f"- {s}" for s in snippets)
    prompt = f"""These snippets are from Failory.com (a startup failure database) about "{idea}":

{combined}

Extract specific company names that failed. Return JSON array only:
[{{"name": "Company Name", "died": "year or null", "summary": "brief failure reason"}}]

Return [] if no clear company names found."""

    try:
        resp = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=400,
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
    for item in data[:6]:
        name = item.get("name", "").strip()
        if name:
            companies.append(DeadCompany(
                name=name,
                died=item.get("died"),
                source="failory",
                raw_description=item.get("summary", ""),
                summary=item.get("summary", ""),
            ))
    return companies


async def search_failory(idea: str) -> list[DeadCompany]:
    snippets = await _search_failory_via_ddg(idea)
    return _extract_from_snippets(snippets, idea)
