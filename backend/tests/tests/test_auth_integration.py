# tests/test_auth_integration.py
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.db.models import Base
from app.db.database import get_db

# -------- Test DB Setup --------

SQLALCHEMY_DATABASE_URL = "sqlite:///./test_auth.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

client = TestClient(app)

# -------- Tests --------


def test_register_user():
    response = client.post(
        "/api/register",
        json={"email": "test@example.com", "password": "StrongPass123"},
    )
    assert response.status_code == 201
    data = response.json()
    assert "access_token" in data
    assert "csrf_token" in data


def test_login_success():
    response = client.post(
        "/api/login",
        json={"email": "test@example.com", "password": "StrongPass123"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "csrf_token" in data


def test_login_invalid_password():
    response = client.post(
        "/api/login",
        json={"email": "test@example.com", "password": "wrong_pass"},
    )
    assert response.status_code == 401
