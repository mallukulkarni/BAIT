from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel


class OptionOut(BaseModel):
    id: str
    text: str
    # is_correct is intentionally excluded from list responses


class ScenarioListItem(BaseModel):
    id: int
    title: str
    category: str
    description: str
    difficulty: str
    is_active: bool

    model_config = {"from_attributes": True}


class ScenarioDetail(BaseModel):
    id: int
    title: str
    category: str
    description: str
    message_content: str
    options: list[OptionOut]
    difficulty: str

    model_config = {"from_attributes": True}


class AttemptRequest(BaseModel):
    scenario_id: int
    selected_option_id: str
    time_taken_seconds: Optional[int] = None


class CorrectOptionOut(BaseModel):
    id: str
    text: str
    explanation: str


class AttemptResult(BaseModel):
    is_correct: bool
    correct_option: CorrectOptionOut
    explanation: str
    score_earned: int
    warning_signs: list[str]
    recommended_action: str


class AttemptHistoryItem(BaseModel):
    id: int
    scenario_id: int
    scenario_title: Optional[str]
    selected_option_id: str
    is_correct: bool
    score: int
    time_taken_seconds: Optional[int]
    attempted_at: datetime

    model_config = {"from_attributes": True}
