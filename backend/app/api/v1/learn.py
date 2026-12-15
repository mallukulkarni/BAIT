"""
Learning lessons endpoints.
"""
import json
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db, get_optional_user
from app.models.models import LearningLesson, LessonProgress, User
from app.schemas.learn import (
    CategoryOut,
    LessonDetail,
    LessonListItem,
    LessonProgressOut,
    LessonProgressRequest,
    QuizOption,
    QuizQuestion,
)

router = APIRouter()

CATEGORIES = [
    {"name": "phishing", "label": "Phishing Recognition"},
    {"name": "payment_safety", "label": "Payment Safety"},
    {"name": "url_awareness", "label": "URL Awareness"},
    {"name": "social_engineering", "label": "Social Engineering"},
    {"name": "data_protection", "label": "Data Protection"},
]


def _parse_json_field(raw: str, default):
    try:
        return json.loads(raw)
    except Exception:
        return default


def _lesson_to_detail(lesson: LearningLesson, progress: Optional[LessonProgress]) -> LessonDetail:
    quiz_raw = _parse_json_field(lesson.quiz_questions, [])
    quiz = [
        QuizQuestion(
            question=q["question"],
            options=[QuizOption(text=o["text"], is_correct=o["is_correct"]) for o in q.get("options", [])],
        )
        for q in quiz_raw
    ]
    return LessonDetail(
        id=lesson.id,
        title=lesson.title,
        category=lesson.category,
        content=lesson.content,
        warning_signs=_parse_json_field(lesson.warning_signs, []),
        recommended_actions=_parse_json_field(lesson.recommended_actions, []),
        practical_example=lesson.practical_example,
        quiz_questions=quiz,
        difficulty=lesson.difficulty,
        estimated_minutes=lesson.estimated_minutes,
        completed=progress.completed if progress else None,
        quiz_score=progress.quiz_score if progress else None,
    )


@router.get("/categories", response_model=list[CategoryOut])
def list_categories(db: Session = Depends(get_db)):
    result = []
    for cat in CATEGORIES:
        count = db.query(LearningLesson).filter(
            LearningLesson.category == cat["name"],
            LearningLesson.is_active == True,  # noqa
        ).count()
        result.append(CategoryOut(name=cat["name"], label=cat["label"], lesson_count=count))
    return result


@router.get("/lessons", response_model=list[LessonListItem])
def list_lessons(
    category: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    q = db.query(LearningLesson).filter(LearningLesson.is_active == True)  # noqa
    if category:
        q = q.filter(LearningLesson.category == category)
    lessons = q.order_by(LearningLesson.id).all()

    completed_ids = set()
    if current_user:
        completed_ids = {
            lp.lesson_id
            for lp in db.query(LessonProgress).filter(
                LessonProgress.user_id == current_user.id,
                LessonProgress.completed == True,  # noqa
            ).all()
        }

    return [
        LessonListItem(
            id=l.id,
            title=l.title,
            category=l.category,
            difficulty=l.difficulty,
            estimated_minutes=l.estimated_minutes,
            is_active=l.is_active,
            completed=l.id in completed_ids if current_user else None,
        )
        for l in lessons
    ]


@router.get("/lessons/{lesson_id}", response_model=LessonDetail)
def get_lesson(
    lesson_id: int,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    lesson = db.query(LearningLesson).filter(
        LearningLesson.id == lesson_id,
        LearningLesson.is_active == True,  # noqa
    ).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found.")

    progress = None
    if current_user:
        progress = db.query(LessonProgress).filter(
            LessonProgress.user_id == current_user.id,
            LessonProgress.lesson_id == lesson_id,
        ).first()

    return _lesson_to_detail(lesson, progress)


@router.post("/progress", response_model=LessonProgressOut)
def update_progress(
    payload: LessonProgressRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    lesson = db.query(LearningLesson).filter(LearningLesson.id == payload.lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found.")

    progress = db.query(LessonProgress).filter(
        LessonProgress.user_id == current_user.id,
        LessonProgress.lesson_id == payload.lesson_id,
    ).first()

    if not progress:
        progress = LessonProgress(user_id=current_user.id, lesson_id=payload.lesson_id)
        db.add(progress)

    progress.completed = payload.completed
    if payload.quiz_score is not None:
        progress.quiz_score = payload.quiz_score
    if payload.completed:
        from datetime import datetime, timezone
        progress.completed_at = datetime.now(timezone.utc)

    db.commit()
    db.refresh(progress)
    return LessonProgressOut(
        lesson_id=progress.lesson_id,
        completed=progress.completed,
        quiz_score=progress.quiz_score,
        completed_at=progress.completed_at,
    )
