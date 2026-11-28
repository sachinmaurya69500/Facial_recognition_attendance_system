import pytest
from fastapi.testclient import TestClient
from app.main import app, create_user_session
from app.database import db_cursor

@pytest.fixture
def client():
    return TestClient(app)

def test_student_overview_endpoint_success(client):
    """Test that student attendance overview returns 200 with complete profile and summary."""
    with db_cursor() as cur:
        cur.execute("SELECT id, username, role, student_id, display_name FROM users WHERE role = 'student' AND student_id IS NOT NULL LIMIT 1")
        student = cur.fetchone()

    assert student is not None, "At least one student should exist in database"
    token, _ = create_user_session(student)

    resp = client.get("/student/attendance/overview", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200, f"Expected 200 OK, got {resp.status_code}: {resp.text}"
    data = resp.json()

    assert "profile" in data
    assert "attendance" in data
    assert "summary" in data
    assert "present" in data["summary"]
    assert "absent" in data["summary"]
    assert "overall_percentage" in data["summary"]
    assert data["profile"]["student_id"] == student["student_id"]

def test_student_overview_unlinked_account_fallback(client):
    """Test that students without student_id in users table fallback gracefully instead of throwing 422/500."""
    unlinked_user = {"id": 999991, "username": "STU_TEMP_99", "role": "student", "student_id": None}
    token, _ = create_user_session(unlinked_user)

    resp = client.get("/student/attendance/overview", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200, f"Expected 200 fallback, got {resp.status_code}: {resp.text}"
    data = resp.json()
    assert "profile" in data
    assert data["profile"]["student_id"] == "STU_TEMP_99"

def test_student_attendance_sessions_structured_data(client):
    """Test that /student/attendance-sessions returns structured session details."""
    with db_cursor() as cur:
        cur.execute("SELECT id, username, role, student_id, display_name FROM users WHERE role = 'student' AND student_id IS NOT NULL LIMIT 1")
        student = cur.fetchone()

    assert student is not None
    token, _ = create_user_session(student)

    resp = client.get("/student/attendance-sessions", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    data = resp.json()
    assert "sessions" in data
    assert isinstance(data["sessions"], list)
    if data["sessions"]:
        first = data["sessions"][0]
        assert "session_id" in first
        assert "course" in first
        assert "room" in first
        assert "event_date" in first
        assert "starts_at" in first
        assert "ends_at" in first
        assert "session_status" in first
        assert "teacher_name" in first

