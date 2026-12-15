from datetime import datetime
from typing import Optional

from pydantic import BaseModel, model_validator


class UserOut(BaseModel):
    id: int
    email: str
    display_name: str
    full_name: Optional[str] = None
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}

    @model_validator(mode="after")
    def populate_full_name(self):
        if not self.full_name and self.display_name:
            self.full_name = self.display_name
        return self


class UserUpdateRequest(BaseModel):
    display_name: Optional[str] = None
    full_name: Optional[str] = None


class PreferenceOut(BaseModel):
    language: str
    theme: str
    literacy_level: str
    updated_at: datetime

    model_config = {"from_attributes": True}


class PreferenceUpdateRequest(BaseModel):
    language: Optional[str] = None
    theme: Optional[str] = None
    literacy_level: Optional[str] = None


class SkillsOut(BaseModel):
    phishing: int
    url_awareness: int
    payment_safety: int
    social_engineering: int
    data_protection: int


class StatsOut(BaseModel):
    lessons_completed: int
    simulations_done: int
    overall_score: int


class RecommendedLesson(BaseModel):
    id: int
    title: str
    category: str
    difficulty: str
    estimated_minutes: int

    model_config = {"from_attributes": True}


class DashboardOut(BaseModel):
    user: dict
    stats: StatsOut
    skills: SkillsOut
    recommended_lessons: list[RecommendedLesson]
    recent_simulation_score: Optional[int]
    is_new_user: bool


class AssessmentOut(BaseModel):
    phishing_score: int
    url_awareness_score: int
    payment_safety_score: int
    social_engineering_score: int
    data_protection_score: int
    overall_score: int
    computed_at: datetime

    model_config = {"from_attributes": True}


class SimulationHistoryItem(BaseModel):
    id: int
    scenario_id: int
    scenario_title: Optional[str] = None
    category: Optional[str] = None
    chosen_action: Optional[str] = None
    is_correct: bool
    score: int
    attempted_at: datetime
    completed_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class LessonHistoryItem(BaseModel):
    id: int
    lesson_id: int
    lesson_title: Optional[str] = None
    category: Optional[str] = None
    completed: bool
    quiz_score: Optional[int] = None
    completed_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class ProgressOut(BaseModel):
    simulations_completed: int = 0
    total_scenarios: int = 10
    correct_decisions: int = 0
    lessons_completed: int = 0
    total_lessons: int = 12
    simulation_history: list[SimulationHistoryItem] = []
    lesson_history: list[LessonHistoryItem] = []
