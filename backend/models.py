from pydantic import BaseModel


class DeadCompany(BaseModel):
    name: str
    founded: str | None = None
    died: str | None = None
    funding_raised: str | None = None
    cause_of_death: str = "Unknown"
    epitaph: str = ""
    summary: str = ""
    source: str = "web"
    url: str | None = None
    raw_description: str = ""


class SearchRequest(BaseModel):
    idea: str


class SearchResponse(BaseModel):
    companies: list[DeadCompany]
    pattern_summary: str
    top_killers: list[str]
    total_found: int
