import os
import httpx
from models import DeadCompany


CRUNCHBASE_KEY = os.getenv("CRUNCHBASE_API_KEY", "")
BASE_URL = "https://api.crunchbase.com/api/v4"


async def search_crunchbase(idea: str) -> list[DeadCompany]:
    if not CRUNCHBASE_KEY:
        return []

    keywords = idea.lower().split()[:5]
    query_str = " ".join(keywords)

    payload = {
        "field_ids": [
            "identifier", "short_description", "founded_on",
            "closed_on", "funding_total", "homepage_url", "status"
        ],
        "query": [
            {"type": "predicate", "field_id": "status", "operator_id": "includes", "values": ["closed"]},
            {"type": "predicate", "field_id": "short_description", "operator_id": "contains", "values": keywords[:3]}
        ],
        "limit": 15
    }

    headers = {"X-cb-user-key": CRUNCHBASE_KEY}

    try:
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.post(
                f"{BASE_URL}/searches/organizations",
                json=payload,
                headers=headers
            )
            resp.raise_for_status()
            data = resp.json()
    except Exception:
        return []

    companies = []
    for entity in data.get("entities", []):
        props = entity.get("properties", {})
        name = props.get("identifier", {}).get("value", "Unknown")
        funding = props.get("funding_total", {})
        funding_str = None
        if funding and funding.get("value_usd"):
            usd = funding["value_usd"]
            if usd >= 1_000_000:
                funding_str = f"${usd / 1_000_000:.1f}M"
            else:
                funding_str = f"${usd / 1_000:.0f}K"

        companies.append(DeadCompany(
            name=name,
            founded=props.get("founded_on", {}).get("value"),
            died=props.get("closed_on", {}).get("value"),
            funding_raised=funding_str,
            source="crunchbase",
            url=props.get("homepage_url"),
            raw_description=props.get("short_description", ""),
        ))

    return companies
