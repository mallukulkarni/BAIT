"""
User profile, preferences, dashboard, assessment, and progress endpoints.
"""
import json

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db
from app.models.models import (
    AnalysisHistory,
    LearningLesson,
    LessonProgress,
    SimulationAttempt,
    SimulationScenario,
    User,
    UserAssessment,
    UserPreference,
)
from app.schemas.users import (
    AssessmentOut,
    DashboardOut,
    LessonHistoryItem,
    PreferenceOut,
    PreferenceUpdateRequest,
    ProgressOut,
    RecommendedLesson,
    SimulationHistoryItem,
    SkillsOut,
    StatsOut,
    UserOut,
    UserUpdateRequest,
)
from app.services.scoring_engine import calculate_skill_score, get_recommended_lessons

router = APIRouter()


@router.get("/me", response_model=UserOut)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user


@router.put("/me", response_model=UserOut)
def update_me(
    payload: UserUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    name = (payload.display_name or payload.full_name or "").strip()
    if name:
        current_user.display_name = name
    db.commit()
    db.refresh(current_user)
    return current_user


@router.get("/me/preferences", response_model=PreferenceOut)
def get_preferences(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    pref = db.query(UserPreference).filter(UserPreference.user_id == current_user.id).first()
    if not pref:
        pref = UserPreference(user_id=current_user.id)
        db.add(pref)
        db.commit()
        db.refresh(pref)
    return pref


@router.put("/me/preferences", response_model=PreferenceOut)
def update_preferences(
    payload: PreferenceUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    pref = db.query(UserPreference).filter(UserPreference.user_id == current_user.id).first()
    if not pref:
        pref = UserPreference(user_id=current_user.id)
        db.add(pref)

    if payload.language is not None:
        if payload.language not in ("en", "kn", "hi"):
            raise HTTPException(status_code=400, detail="Invalid language. Choose en, kn, or hi.")
        pref.language = payload.language
    if payload.theme is not None:
        if payload.theme not in ("light", "dark", "system"):
            raise HTTPException(status_code=400, detail="Invalid theme. Choose light, dark, or system.")
        pref.theme = payload.theme
    if payload.literacy_level is not None:
        if payload.literacy_level not in ("beginner", "intermediate", "advanced"):
            raise HTTPException(status_code=400, detail="Invalid literacy_level.")
        pref.literacy_level = payload.literacy_level

    db.commit()
    db.refresh(pref)
    return pref


@router.get("/me/dashboard", response_model=DashboardOut)
def get_dashboard(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    uid = current_user.id

    lessons_completed = (
        db.query(LessonProgress)
        .filter(LessonProgress.user_id == uid, LessonProgress.completed == True)  # noqa
        .count()
    )
    simulations_done = (
        db.query(SimulationAttempt)
        .filter(SimulationAttempt.user_id == uid)
        .count()
    )

    assessment = db.query(UserAssessment).filter(UserAssessment.user_id == uid).first()
    overall = assessment.overall_score if assessment else 0

    skills = SkillsOut(
        phishing=assessment.phishing_score if assessment else 0,
        url_awareness=assessment.url_awareness_score if assessment else 0,
        payment_safety=assessment.payment_safety_score if assessment else 0,
        social_engineering=assessment.social_engineering_score if assessment else 0,
        data_protection=assessment.data_protection_score if assessment else 0,
    )

    # Recommended lessons
    if assessment:
        rec_lessons = get_recommended_lessons(assessment, uid, db)
    else:
        from app.models.models import LearningLesson
        rec_lessons = db.query(LearningLesson).filter(LearningLesson.is_active == True).limit(3).all()  # noqa

    recommended = [
        RecommendedLesson(
            id=l.id, title=l.title, category=l.category,
            difficulty=l.difficulty, estimated_minutes=l.estimated_minutes,
        )
        for l in rec_lessons
    ]

    # Recent simulation score
    last_attempt = (
        db.query(SimulationAttempt)
        .filter(SimulationAttempt.user_id == uid)
        .order_by(SimulationAttempt.attempted_at.desc())
        .first()
    )
    recent_score = last_attempt.score if last_attempt else None

    is_new = simulations_done == 0 and lessons_completed == 0

    return DashboardOut(
        user={"name": current_user.display_name, "email": current_user.email},
        stats=StatsOut(
            lessons_completed=lessons_completed,
            simulations_done=simulations_done,
            overall_score=overall,
        ),
        skills=skills,
        recommended_lessons=recommended,
        recent_simulation_score=recent_score,
        is_new_user=is_new,
    )


@router.get("/me/assessment", response_model=AssessmentOut)
def get_assessment(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    assessment = db.query(UserAssessment).filter(UserAssessment.user_id == current_user.id).first()
    if not assessment:
        raise HTTPException(status_code=404, detail="No assessment yet. Complete some simulations first.")
    return assessment


def _get_option_text(scenario, option_id: str) -> str:
    if not scenario or not scenario.options:
        return option_id
    try:
        opts = json.loads(scenario.options)
        for o in opts:
            if o.get("id") == option_id:
                return o.get("text", option_id)
    except Exception:
        pass
    return option_id


@router.get("/me/progress", response_model=ProgressOut)
def get_progress(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    uid = current_user.id

    sim_attempts = (
        db.query(SimulationAttempt)
        .filter(SimulationAttempt.user_id == uid)
        .order_by(SimulationAttempt.attempted_at.desc())
        .limit(50)
        .all()
    )
    sim_history = [
        SimulationHistoryItem(
            id=a.id,
            scenario_id=a.scenario_id,
            scenario_title=a.scenario.title if a.scenario else None,
            category=a.scenario.category if a.scenario else None,
            chosen_action=_get_option_text(a.scenario, a.selected_option_id),
            is_correct=a.is_correct,
            score=a.score,
            attempted_at=a.attempted_at,
            completed_at=a.attempted_at,
        )
        for a in sim_attempts
    ]

    lesson_prog = (
        db.query(LessonProgress)
        .filter(LessonProgress.user_id == uid)
        .order_by(LessonProgress.completed_at.desc())
        .limit(50)
        .all()
    )
    lesson_history = [
        LessonHistoryItem(
            id=lp.id,
            lesson_id=lp.lesson_id,
            lesson_title=lp.lesson.title if lp.lesson else None,
            category=lp.lesson.category if lp.lesson else None,
            completed=lp.completed,
            quiz_score=lp.quiz_score,
            completed_at=lp.completed_at,
        )
        for lp in lesson_prog
    ]

    total_scenarios = db.query(SimulationScenario).filter(SimulationScenario.is_active == True).count()  # noqa
    total_lessons = db.query(LearningLesson).filter(LearningLesson.is_active == True).count()  # noqa
    simulations_completed = len(sim_attempts)
    correct_decisions = sum(1 for a in sim_attempts if a.is_correct)
    lessons_completed = sum(1 for lp in lesson_prog if lp.completed)

    return ProgressOut(
        simulations_completed=simulations_completed,
        total_scenarios=total_scenarios or 10,
        correct_decisions=correct_decisions,
        lessons_completed=lessons_completed,
        total_lessons=total_lessons or 12,
        simulation_history=sim_history,
        lesson_history=lesson_history,
    )


@router.delete("/me/analysis-history", status_code=status.HTTP_204_NO_CONTENT)
def clear_analysis_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    db.query(AnalysisHistory).filter(AnalysisHistory.user_id == current_user.id).delete()
    db.commit()
