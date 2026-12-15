"""
Tests for learning lessons endpoints.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base
from app.core.dependencies import get_db
from app.services.seed_data import seed_data

TEST_DB_URL = "sqlite:///./test_learn.db"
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
        "email": "learner@example.com",
        "display_name": "Learner",
        "password": "securepass123",
    })
    login = client.post("/api/v1/auth/login", data={
        "username": "learner@example.com", "password": "securepass123",
    })
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


def test_get_lessons_returns_list(client):
    resp = client.get("/api/v1/learn/lessons")
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)
    assert len(data) >= 1


def test_get_lesson_detail(client):
    lessons = client.get("/api/v1/learn/lessons").json()
    lid = lessons[0]["id"]
    resp = client.get(f"/api/v1/learn/lessons/{lid}")
    assert resp.status_code == 200
    data = resp.json()
    assert "content" in data
    assert "warning_signs" in data
    assert "quiz_questions" in data


def test_get_lesson_not_found(client):
    resp = client.get("/api/v1/learn/lessons/99999")
    assert resp.status_code == 404


def test_mark_lesson_complete_requires_auth(client):
    resp = client.post("/api/v1/learn/progress", json={
        "lesson_id": 1, "completed": True,
    })
    assert resp.status_code == 401


def test_mark_lesson_complete(client, auth_headers):
    lessons = client.get("/api/v1/learn/lessons").json()
    lid = lessons[0]["id"]
    resp = client.post("/api/v1/learn/progress", json={
        "lesson_id": lid, "completed": True, "quiz_score": 100,
    }, headers=auth_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert data["completed"] is True
    assert data["quiz_score"] == 100


def test_completed_flag_shown_for_auth_user(client, auth_headers):
    lessons = client.get("/api/v1/learn/lessons").json()
    lid = lessons[0]["id"]
    client.post("/api/v1/learn/progress", json={
        "lesson_id": lid, "completed": True,
    }, headers=auth_headers)
    resp = client.get("/api/v1/learn/lessons", headers=auth_headers)
    lesson = next(l for l in resp.json() if l["id"] == lid)
    assert lesson["completed"] is True


def test_get_categories(client):
    resp = client.get("/api/v1/learn/categories")
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)
    names = [c["name"] for c in data]
    assert "phishing" in names
    assert "payment_safety" in names


def test_progress_dashboard_updates(client, auth_headers):
    lessons = client.get("/api/v1/learn/lessons").json()
    lid = lessons[0]["id"]
    client.post("/api/v1/learn/progress", json={"lesson_id": lid, "completed": True}, headers=auth_headers)
    resp = client.get("/api/v1/users/me/dashboard", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["stats"]["lessons_completed"] >= 1
