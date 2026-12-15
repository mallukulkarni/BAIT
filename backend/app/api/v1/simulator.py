"""
Scam Simulator endpoints.
"""
import json
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db, get_optional_user
from app.models.models import SimulationAttempt, SimulationScenario, User
from app.schemas.simulator import (
    AttemptHistoryItem,
    AttemptRequest,
    AttemptResult,
    CorrectOptionOut,
    OptionOut,
    ScenarioDetail,
    ScenarioListItem,
)
from app.services.scoring_engine import calculate_skill_score

router = APIRouter()

SCORE_PER_CORRECT = 10


def _parse_options(options_json: str) -> list[dict]:
    try:
        return json.loads(options_json)
    except Exception:
        return []


@router.get("/scenarios", response_model=list[ScenarioListItem])
def list_scenarios(db: Session = Depends(get_db)):
    scenarios = (
        db.query(SimulationScenario)
        .filter(SimulationScenario.is_active == True)  # noqa
        .order_by(SimulationScenario.id)
        .all()
    )
    return scenarios


@router.get("/scenarios/{scenario_id}", response_model=ScenarioDetail)
def get_scenario(scenario_id: int, db: Session = Depends(get_db)):
    scenario = db.query(SimulationScenario).filter(
        SimulationScenario.id == scenario_id,
        SimulationScenario.is_active == True,  # noqa
    ).first()
    if not scenario:
        raise HTTPException(status_code=404, detail="Scenario not found.")

    raw_options = _parse_options(scenario.options)
    options_out = [OptionOut(id=o["id"], text=o["text"]) for o in raw_options]

    return ScenarioDetail(
        id=scenario.id,
        title=scenario.title,
        category=scenario.category,
        description=scenario.description,
        message_content=scenario.message_content,
        options=options_out,
        difficulty=scenario.difficulty,
    )


@router.post("/attempt", response_model=AttemptResult)
def submit_attempt(
    payload: AttemptRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    scenario = db.query(SimulationScenario).filter(
        SimulationScenario.id == payload.scenario_id,
        SimulationScenario.is_active == True,  # noqa
    ).first()
    if not scenario:
        raise HTTPException(status_code=404, detail="Scenario not found.")

    options = _parse_options(scenario.options)
    option_map = {o["id"]: o for o in options}

    if payload.selected_option_id not in option_map:
        raise HTTPException(status_code=400, detail="Invalid option ID.")

    correct_option = next((o for o in options if o.get("is_correct")), None)
    if not correct_option:
        raise HTTPException(status_code=500, detail="Scenario configuration error.")

    selected = option_map[payload.selected_option_id]
    is_correct = selected.get("is_correct", False)
    score_earned = SCORE_PER_CORRECT if is_correct else 0

    attempt = SimulationAttempt(
        user_id=current_user.id,
        scenario_id=scenario.id,
        selected_option_id=payload.selected_option_id,
        is_correct=is_correct,
        score=score_earned,
        time_taken_seconds=payload.time_taken_seconds,
    )
    db.add(attempt)
    db.commit()

    # Recalculate skill scores asynchronously-style (synchronous here for simplicity)
    try:
        calculate_skill_score(current_user.id, db)
    except Exception:
        pass  # Do not fail the response if scoring fails

    warning_signs = json.loads(scenario.warning_signs) if scenario.warning_signs else []

    return AttemptResult(
        is_correct=is_correct,
        correct_option=CorrectOptionOut(
            id=correct_option["id"],
            text=correct_option["text"],
            explanation=correct_option.get("explanation", ""),
        ),
        explanation=selected.get("explanation", ""),
        score_earned=score_earned,
        warning_signs=warning_signs,
        recommended_action=scenario.recommended_action,
    )


@router.get("/history", response_model=list[AttemptHistoryItem])
def get_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    attempts = (
        db.query(SimulationAttempt)
        .filter(SimulationAttempt.user_id == current_user.id)
        .order_by(SimulationAttempt.attempted_at.desc())
        .limit(100)
        .all()
    )
    return [
        AttemptHistoryItem(
            id=a.id,
            scenario_id=a.scenario_id,
            scenario_title=a.scenario.title if a.scenario else None,
            selected_option_id=a.selected_option_id,
            is_correct=a.is_correct,
            score=a.score,
            time_taken_seconds=a.time_taken_seconds,
            attempted_at=a.attempted_at,
        )
        for a in attempts
    ]
