import pytest
from fastapi.testclient import TestClient
from app.main import app, password_hash
from app.session_manager import create_user_session
from app.database import get_db_connection

client = TestClient(app)

@pytest.fixture(scope="module")
def admin_auth_token():
    token, _ = create_user_session({"id": 1, "username": "admin", "role": "admin"})
    return token

def test_faculty_monitoring_endpoint_authorized(admin_auth_token):
    resp = client.get(
        "/admin/faculty-monitoring",
        headers={"Authorization": f"Bearer {admin_auth_token}", "Cache-Control": "no-cache"},
    )
    assert resp.status_code == 200
    assert resp.headers.get("X-Data-Sync") == "live"
    data = resp.json()
    assert "summary" in data
    assert "faculties" in data
    assert "sessions" in data
    assert isinstance(data["summary"]["total_faculty"], int)
    assert isinstance(data["summary"]["compliance_rate"], (int, float))


def test_faculty_monitoring_unauthorized():
    resp = client.get("/admin/faculty-monitoring")
    assert resp.status_code == 401
