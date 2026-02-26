from pydantic import BaseModel
from typing import List, Dict

class SectorAnalysis(BaseModel):
    growth_rate: str
    market_size: str
    risk_level: str
    opportunities: List[str]

class AnalyzeResponse(BaseModel):
    sector: str
    user: str
    analysis: SectorAnalysis
    markdown_report: str