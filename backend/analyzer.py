import json
import os
import anthropic
from models import DeadCompany


CAUSE_OPTIONS = [
    "No PMF", "Ran out of money", "Competition", "Bad timing",
    "Regulatory", "Founder conflict", "Pivot", "Unknown"
]

SYSTEM_PROMPT = """You are a startup post-mortem analyst specializing in the Indian startup ecosystem (but covering global startups too).
Given information about a failed startup, extract structured failure data.

Always respond with valid JSON only — no markdown, no commentary.

Cause of death must be exactly one of:
No PMF | Ran out of money | Competition | Bad timing | Regulatory | Founder conflict | Pivot | Unknown"""


def _make_client() -> anthropic.Anthropic | None:
    key = os.getenv("ANTHROPIC_API_KEY", "")
    if not key or key.startswith("your-key"):
        return None
    return anthropic.Anthropic(api_key=key)


async def analyze_companies(companies: list[DeadCompany], idea: str) -> list[DeadCompany]:
    if not companies:
        return companies

    client = _make_client()

    analyzed = []
    for company in companies:
        # Curated DBs are pre-verified — never let Claude overwrite or fabricate
        if company.source in ("india_db", "global_db") and company.epitaph and company.summary:
            analyzed.append(company)
            continue

        # Wikidata entries have only a 1-line description — not enough for Claude to work from.
        # Use it as-is; cause stays Unknown unless already set.
        if company.source == "wikidata":
            company.cause_of_death = company.cause_of_death or "Unknown"
            company.epitaph = company.epitaph or f"{company.name}: dissolved."
            # summary is already the Wikidata description; leave it
            analyzed.append(company)
            continue

        if not client:
            company.cause_of_death = company.cause_of_death or "Unknown"
            company.epitaph = company.epitaph or "Died before its time."
            company.summary = company.summary or ""
            analyzed.append(company)
            continue

        # Only call Claude when we have real source text to reason from
        description = (company.raw_description or "").strip()
        if len(description) < 80:
            # Not enough real data — don't fabricate
            company.cause_of_death = company.cause_of_death or "Unknown"
            company.epitaph = company.epitaph or "Died before its time."
            analyzed.append(company)
            continue

        prompt = f"""Analyze this failed startup using ONLY the information provided below.
Do NOT invent facts, dates, or funding amounts not present in the description.
If the description is too thin to determine cause or write an accurate summary, use "Unknown" and leave summary blank.

Name: {company.name}
Founded: {company.founded or 'unknown'}
Closed: {company.died or 'unknown'}
Funding: {company.funding_raised or 'unknown'}
Description: {description}

Return JSON:
{{
  "cause_of_death": "<one of the allowed causes, or Unknown if uncertain>",
  "epitaph": "<pithy tombstone one-liner, max 10 words, past tense — based only on facts above>",
  "summary": "<2-3 sentences grounded strictly in the description above, or empty string if insufficient data>"
}}"""

        try:
            resp = client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=300,
                system=[{
                    "type": "text",
                    "text": SYSTEM_PROMPT,
                    "cache_control": {"type": "ephemeral"}
                }],
                messages=[{"role": "user", "content": prompt}]
            )
            data = json.loads(resp.content[0].text)
            if not company.cause_of_death or company.cause_of_death == "Unknown":
                company.cause_of_death = data.get("cause_of_death", "Unknown")
            if not company.epitaph:
                company.epitaph = data.get("epitaph", "")
            if not company.summary:
                company.summary = data.get("summary", "")
        except Exception:
            company.cause_of_death = company.cause_of_death or "Unknown"
            company.epitaph = company.epitaph or "Died before its time."

        analyzed.append(company)

    return analyzed


async def analyze_pattern(companies: list[DeadCompany], idea: str) -> tuple[str, list[str]]:
    if not companies:
        return (
            "No historical failures found for this idea in India or globally — either truly novel or yet to be tried at scale.",
            []
        )

    client = _make_client()
    if not client:
        causes = [c.cause_of_death for c in companies if c.cause_of_death != "Unknown"]
        top = list(dict.fromkeys(causes))[:2]
        return f"Multiple companies in India and globally have tried '{idea}' and failed.", top

    names_causes = "\n".join(
        f"- {c.name} ({c.source}): {c.cause_of_death} ({c.died or '?'})" for c in companies
    )

    prompt = f"""These startups tried "{idea}" and failed (mix of Indian and global companies):

{names_causes}

Return JSON:
{{
  "pattern_summary": "<2-3 sentences: what patterns emerge? Why does this idea keep failing in India and globally?>",
  "top_killers": ["<cause1>", "<cause2>"]
}}"""

    try:
        resp = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=300,
            system=[{
                "type": "text",
                "text": SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"}
            }],
            messages=[{"role": "user", "content": prompt}]
        )
        data = json.loads(resp.content[0].text)
        return data.get("pattern_summary", ""), data.get("top_killers", [])
    except Exception:
        causes = [c.cause_of_death for c in companies if c.cause_of_death != "Unknown"]
        top = list(dict.fromkeys(causes))[:2]
        return f"Multiple companies have tried '{idea}' and failed.", top
