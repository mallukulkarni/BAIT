from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class QuizOption(BaseModel):
    text: str
    is_correct: bool


class QuizQuestion(BaseModel):
    question: str
    options: list[QuizOption]


class LessonListItem(BaseModel):
    id: int
    title: str
    category: str
    difficulty: str
    estimated_minutes: int
    is_active: bool
    completed: Optional[bool] = None  # set if user is authenticated

    model_config = {"from_attributes": True}


class LessonDetail(BaseModel):
    id: int
    title: str
    category: str
    content: str
    warning_signs: list[str]
    recommended_actions: list[str]
    practical_example: str
    quiz_questions: list[QuizQuestion]
    difficulty: str
    estimated_minutes: int
    completed: Optional[bool] = None
    quiz_score: Optional[int] = None

    model_config = {"from_attributes": True}


class LessonProgressRequest(BaseModel):
    lesson_id: int
    completed: bool
    quiz_score: Optional[int] = None


class LessonProgressOut(BaseModel):
    lesson_id: int
    completed: bool
    quiz_score: Optional[int]
    completed_at: Optional[datetime]

    model_config = {"from_attributes": True}


class CategoryOut(BaseModel):
    name: str
    label: str
    lesson_count: int
