"""
Tests for authentication endpoints.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base
from app.core.dependencies import get_db

# Use an in-memory SQLite DB for tests
TEST_DB_URL = "sqlite:///./test_bait.db"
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
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    return TestClient(app)


def test_register_new_user(client):
    resp = client.post("/api/v1/auth/register", json={
        "email": "test@example.com",
        "display_name": "Test User",
        "password": "securepass123",
        "language": "en",
        "literacy_level": "beginner",
    })
    assert resp.status_code == 201
    data = resp.json()
    assert "access_token" in data
    assert data["user"]["email"] == "test@example.com"
    assert data["user"]["display_name"] == "Test User"


def test_register_duplicate_email(client):
    payload = {
        "email": "dup@example.com",
        "display_name": "Dup User",
        "password": "securepass123",
    }
    client.post("/api/v1/auth/register", json=payload)
    resp = client.post("/api/v1/auth/register", json=payload)
    assert resp.status_code == 400
    assert "already exists" in resp.json()["detail"].lower()


def test_register_short_password(client):
    resp = client.post("/api/v1/auth/register", json={
        "email": "pw@example.com",
        "display_name": "PW User",
        "password": "short",
    })
    assert resp.status_code == 422


def test_login_valid(client):
    client.post("/api/v1/auth/register", json={
        "email": "login@example.com",
        "display_name": "Login User",
        "password": "securepass123",
    })
    resp = client.post("/api/v1/auth/login", data={
        "username": "login@example.com",
        "password": "securepass123",
    })
    assert resp.status_code == 200
    assert "access_token" in resp.json()


def test_login_invalid_password(client):
    client.post("/api/v1/auth/register", json={
        "email": "bad@example.com",
        "display_name": "Bad User",
        "password": "securepass123",
    })
    resp = client.post("/api/v1/auth/login", data={
        "username": "bad@example.com",
        "password": "wrongpassword",
    })
    assert resp.status_code == 401


def test_get_current_user(client):
    reg = client.post("/api/v1/auth/register", json={
        "email": "me@example.com",
        "display_name": "Me User",
        "password": "securepass123",
    })
    token = reg.json()["access_token"]
    resp = client.get("/api/v1/users/me", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    assert resp.json()["email"] == "me@example.com"


def test_unauthorized_access(client):
    resp = client.get("/api/v1/users/me")
    assert resp.status_code == 401


def test_health_endpoint(client):
    resp = client.get("/api/v1/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"
