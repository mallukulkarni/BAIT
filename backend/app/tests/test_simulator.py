"""
Tests for the scam simulator endpoints and scoring engine.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base
from app.core.dependencies import get_db
from app.services.seed_data import seed_data

TEST_DB_URL = "sqlite:///./test_simulator.db"
engine = create_engine(TEST_DB_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    seed_data(db)
    db.close()
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def auth_headers(client):
    client.post("/api/v1/auth/register", json={
        "email": "sim@example.com",
        "display_name": "Sim User",
        "password": "securepass123",
    })
    login = client.post("/api/v1/auth/login", data={
        "username": "sim@example.com", "password": "securepass123",
    })
    token = login.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_get_scenarios_returns_list(client):
    resp = client.get("/api/v1/simulator/scenarios")
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)
    assert len(data) >= 1


def test_scenarios_do_not_expose_correct_answers(client):
    resp = client.get("/api/v1/simulator/scenarios")
    for scenario in resp.json():
        assert "is_correct" not in str(scenario)


def test_get_scenario_detail(client):
    scenarios = client.get("/api/v1/simulator/scenarios").json()
    sid = scenarios[0]["id"]
    resp = client.get(f"/api/v1/simulator/scenarios/{sid}")
    assert resp.status_code == 200
    data = resp.json()
    assert "message_content" in data
    assert "options" in data
    assert len(data["options"]) >= 2


def test_correct_answer_gives_score(client, auth_headers):
    scenarios = client.get("/api/v1/simulator/scenarios").json()
    sid = scenarios[0]["id"]
    detail = client.get(f"/api/v1/simulator/scenarios/{sid}").json()
    # We need the correct option — peek directly from DB
    from sqlalchemy.orm import Session
    import json
    db: Session = TestingSessionLocal()
    from app.models.models import SimulationScenario
    s = db.query(SimulationScenario).filter(SimulationScenario.id == sid).first()
    opts = json.loads(s.options)
    correct_id = next(o["id"] for o in opts if o["is_correct"])
    db.close()

    resp = client.post("/api/v1/simulator/attempt", json={
        "scenario_id": sid,
        "selected_option_id": correct_id,
    }, headers=auth_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert data["is_correct"] is True
    assert data["score_earned"] > 0


def test_incorrect_answer_no_score(client, auth_headers):
    scenarios = client.get("/api/v1/simulator/scenarios").json()
    sid = scenarios[0]["id"]
    import json
    from sqlalchemy.orm import Session
    from app.models.models import SimulationScenario
    db: Session = TestingSessionLocal()
    s = db.query(SimulationScenario).filter(SimulationScenario.id == sid).first()
    opts = json.loads(s.options)
    wrong_id = next(o["id"] for o in opts if not o["is_correct"])
    db.close()

    resp = client.post("/api/v1/simulator/attempt", json={
        "scenario_id": sid,
        "selected_option_id": wrong_id,
    }, headers=auth_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert data["is_correct"] is False
    assert data["score_earned"] == 0


def test_attempt_requires_auth(client):
    resp = client.post("/api/v1/simulator/attempt", json={
        "scenario_id": 1, "selected_option_id": "a",
    })
    assert resp.status_code == 401


def test_history_requires_auth(client):
    resp = client.get("/api/v1/simulator/history")
    assert resp.status_code == 401


def test_assessment_updates_after_attempt(client, auth_headers):
    scenarios = client.get("/api/v1/simulator/scenarios").json()
    sid = scenarios[0]["id"]
    import json
    from sqlalchemy.orm import Session
    from app.models.models import SimulationScenario
    db: Session = TestingSessionLocal()
    s = db.query(SimulationScenario).filter(SimulationScenario.id == sid).first()
    opts = json.loads(s.options)
    correct_id = next(o["id"] for o in opts if o["is_correct"])
    db.close()

    client.post("/api/v1/simulator/attempt", json={
        "scenario_id": sid, "selected_option_id": correct_id,
    }, headers=auth_headers)

    resp = client.get("/api/v1/users/me/assessment", headers=auth_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert "overall_score" in data
