"""
Scoring engine — computes UserAssessment from simulation attempts and recommends lessons.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy.orm import Session

from app.models.models import (
    LearningLesson,
    LessonProgress,
    SimulationAttempt,
    SimulationScenario,
    UserAssessment,
)

if TYPE_CHECKING:
    pass

# Maps scenario category → skill field on UserAssessment
CATEGORY_TO_SKILL: dict[str, str] = {
    "phishing": "phishing_score",
    "banking": "phishing_score",
    "upi": "payment_safety_score",
    "job": "social_engineering_score",
    "prize": "social_engineering_score",
    "url": "url_awareness_score",
    "social": "social_engineering_score",
}

# Maps skill field → lesson category
SKILL_TO_LESSON_CATEGORY: dict[str, str] = {
    "phishing_score": "phishing",
    "url_awareness_score": "url_awareness",
    "payment_safety_score": "payment_safety",
    "social_engineering_score": "social_engineering",
    "data_protection_score": "data_protection",
}

ALL_SKILL_FIELDS = list(SKILL_TO_LESSON_CATEGORY.keys())


def calculate_skill_score(user_id: int, db: Session) -> UserAssessment:
    """
    Recalculate skill scores for a user based on all their simulation attempts.
    Upserts (creates or updates) the UserAssessment row.
    """
    attempts = (
        db.query(SimulationAttempt)
        .join(SimulationScenario, SimulationAttempt.scenario_id == SimulationScenario.id)
        .filter(SimulationAttempt.user_id == user_id)
        .all()
    )

    # Accumulate per-skill totals and correct counts
    skill_correct: dict[str, int] = {f: 0 for f in ALL_SKILL_FIELDS}
    skill_total: dict[str, int] = {f: 0 for f in ALL_SKILL_FIELDS}

    for attempt in attempts:
        category = attempt.scenario.category
        skill_field = CATEGORY_TO_SKILL.get(category)
        if skill_field:
            skill_total[skill_field] += 1
            if attempt.is_correct:
                skill_correct[skill_field] += 1

    # Compute per-skill score (0–100)
    scores: dict[str, int] = {}
    for field in ALL_SKILL_FIELDS:
        total = skill_total[field]
        correct = skill_correct[field]
        scores[field] = min(int((correct / total) * 100), 100) if total > 0 else 0

    # Overall score = average of all skills that have been attempted, else 0
    active_scores = [s for f, s in scores.items() if skill_total[f] > 0]
    overall = int(sum(active_scores) / len(active_scores)) if active_scores else 0

    # Upsert UserAssessment
    assessment = (
        db.query(UserAssessment).filter(UserAssessment.user_id == user_id).first()
    )
    if assessment is None:
        assessment = UserAssessment(user_id=user_id)
        db.add(assessment)

    assessment.phishing_score = scores["phishing_score"]
    assessment.url_awareness_score = scores["url_awareness_score"]
    assessment.payment_safety_score = scores["payment_safety_score"]
    assessment.social_engineering_score = scores["social_engineering_score"]
    assessment.data_protection_score = scores["data_protection_score"]
    assessment.overall_score = overall
    assessment.computed_at = datetime.now(timezone.utc)

    db.commit()
    db.refresh(assessment)
    return assessment


def get_recommended_lessons(
    assessment: UserAssessment, user_id: int, db: Session
) -> list[LearningLesson]:
    """
    Return up to 3 lessons from the weakest skill categories that the user has
    not yet completed.
    """
    # Build skill → score map
    skill_scores = {
        "phishing_score": assessment.phishing_score,
        "url_awareness_score": assessment.url_awareness_score,
        "payment_safety_score": assessment.payment_safety_score,
        "social_engineering_score": assessment.social_engineering_score,
        "data_protection_score": assessment.data_protection_score,
    }

    # Sort skills by score ascending (weakest first)
    sorted_skills = sorted(skill_scores.items(), key=lambda x: x[1])

    # Get lesson IDs already completed by user
    completed_ids = {
        lp.lesson_id
        for lp in db.query(LessonProgress)
        .filter(LessonProgress.user_id == user_id, LessonProgress.completed == True)  # noqa: E712
        .all()
    }

    recommendations: list[LearningLesson] = []
    seen_ids: set[int] = set()

    for skill_field, _ in sorted_skills:
        if len(recommendations) >= 3:
            break
        lesson_cat = SKILL_TO_LESSON_CATEGORY.get(skill_field, "")
        lessons = (
            db.query(LearningLesson)
            .filter(
                LearningLesson.category == lesson_cat,
                LearningLesson.is_active == True,  # noqa: E712
            )
            .all()
        )
        for lesson in lessons:
            if len(recommendations) >= 3:
                break
            if lesson.id not in completed_ids and lesson.id not in seen_ids:
                recommendations.append(lesson)
                seen_ids.add(lesson.id)

    return recommendations
