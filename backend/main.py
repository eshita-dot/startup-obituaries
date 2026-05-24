import os
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from models import SearchRequest, SearchResponse
from searchers.aggregator import aggregate_search
from analyzer import analyze_companies, analyze_pattern
from reports import save_report, get_reports

app = FastAPI(title="Startup Obituaries")

# FRONTEND_URL can be a comma-separated list for multiple origins
_raw = os.getenv("FRONTEND_URL", "http://localhost:5173,http://127.0.0.1:5173")
_origins = [o.strip() for o in _raw.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ReportRequest(BaseModel):
    company_name: str
    source: str
    issue: str
    correct_info: str = ""


@app.get("/api/health")
async def health():
    return {"status": "alive"}


@app.post("/api/search", response_model=SearchResponse)
async def search(req: SearchRequest):
    idea = req.idea.strip()
    if not idea:
        raise HTTPException(status_code=400, detail="Idea cannot be empty")
    if len(idea) > 300:
        raise HTTPException(status_code=400, detail="Idea too long")

    companies = await aggregate_search(idea)
    companies = await analyze_companies(companies, idea)
    pattern_summary, top_killers = await analyze_pattern(companies, idea)

    return SearchResponse(
        companies=companies,
        pattern_summary=pattern_summary,
        top_killers=top_killers,
        total_found=len(companies),
    )


@app.post("/api/report")
async def report(req: ReportRequest):
    if not req.company_name.strip():
        raise HTTPException(status_code=400, detail="company_name required")
    if not req.issue.strip():
        raise HTTPException(status_code=400, detail="issue required")
    entry = save_report(
        company_name=req.company_name.strip(),
        source=req.source,
        issue=req.issue.strip(),
        correct_info=req.correct_info.strip(),
    )
    return {"ok": True, "report_id": entry["id"]}


@app.get("/api/reports")
async def reports():
    return get_reports()
