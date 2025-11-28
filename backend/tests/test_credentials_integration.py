# tests/test_credentials_integration.py
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.db.models import Base
from app.db.database import get_db

# -------- Test DB Setup --------

SQLALCHEMY_DATABASE_URL = "sqlite:///./test_creds.db"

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


# -------- Helper: Register + Login --------

def auth_flow():
    reg = client.post(
        "/api/register",
        json={"email": "user@example.com", "password": "Master123"},
    )
    assert reg.status_code == 201
    reg_j = reg.json()

    token = reg_j["access_token"]
    csrf = reg_j["csrf_token"]
    return token, csrf


# -------- Tests --------


def test_create_credential():
    token, csrf = auth_flow()

    response = client.post(
        "/api/credentials/",
        json={
            "site": "example.com",
            "username": "tester",
            "password": "mypw123",
            "csrf_token": csrf,
        },
        headers={
            "Authorization": f"Bearer {token}",
            "X-Master-Password": "Master123",
        }
    )

    assert response.status_code == 201
    data = response.json()
    assert data["site"] == "example.com"
    assert data["username"] == "tester"
    assert data["password"] == "mypw123"


def test_get_credentials():
    token, csrf = auth_flow()

    # Create credential first
    client.post(
        "/api/credentials/",
        json={
            "site": "example.com",
            "username": "tester",
            "password": "mypw123",
            "csrf_token": csrf,
        },
        headers={
            "Authorization": f"Bearer {token}",
            "X-Master-Password": "Master123",
        }
    )

    # Retrieve credentials
    response = client.get(
        "/api/credentials/",
        headers={
            "Authorization": f"Bearer {token}",
            "X-Master-Password": "Master123",
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert data[0]["site"] == "example.com"


def test_delete_credential():
    token, csrf = auth_flow()

    # Create credential
    create = client.post(
        "/api/credentials/",
        json={
            "site": "example.com",
            "username": "tester",
            "password": "mypw123",
            "csrf_token": csrf,
        },
        headers={
            "Authorization": f"Bearer {token}",
            "X-Master-Password": "Master123",
        }
    )
    assert create.status_code == 201
    cred_id = create.json()["id"]

    # Delete credential
    delete = client.delete(
        f"/api/credentials/{cred_id}",
        params={"csrf_token": csrf},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert delete.status_code == 204
