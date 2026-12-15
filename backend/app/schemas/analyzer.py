from typing import Optional

from pydantic import BaseModel


class MessageAnalysisRequest(BaseModel):
    text: str


class URLAnalysisRequest(BaseModel):
    url: str


class IndicatorOut(BaseModel):
    label: str
    weight: int


class AnalysisResult(BaseModel):
    risk_level: str  # 'low', 'suspicious', 'high'
    score: int
    indicators: list[IndicatorOut]
    reasons: list[str]
    recommended_actions: list[str]
    disclaimer: str


class ScreenshotAnalysisResult(BaseModel):
    risk_level: str
    score: int
    indicators: list[IndicatorOut]
    reasons: list[str]
    recommended_actions: list[str]
    disclaimer: str
    ocr_available: bool
    extracted_text: Optional[str] = None
