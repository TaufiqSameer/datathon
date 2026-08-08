from pydantic import BaseModel


class AnalyticsSummary(BaseModel):
    total_cases: int
    open_cases: int
    closed_cases: int