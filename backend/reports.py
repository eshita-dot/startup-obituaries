import json
import os
from datetime import datetime, timezone
from pathlib import Path

REPORTS_FILE = Path(__file__).parent / "data" / "reports.json"


def _load() -> list[dict]:
    if not REPORTS_FILE.exists():
        return []
    try:
        return json.loads(REPORTS_FILE.read_text(encoding="utf-8"))
    except Exception:
        return []


def _save(reports: list[dict]) -> None:
    REPORTS_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORTS_FILE.write_text(json.dumps(reports, indent=2, ensure_ascii=False), encoding="utf-8")


def save_report(company_name: str, source: str, issue: str, correct_info: str = "") -> dict:
    reports = _load()
    entry = {
        "id": len(reports) + 1,
        "company_name": company_name,
        "source": source,
        "issue": issue,
        "correct_info": correct_info,
        "reported_at": datetime.now(timezone.utc).isoformat(),
        "status": "open",
    }
    reports.append(entry)
    _save(reports)
    return entry


def get_reports() -> list[dict]:
    return _load()
