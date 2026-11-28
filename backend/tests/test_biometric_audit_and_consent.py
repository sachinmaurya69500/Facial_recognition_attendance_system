import pytest
from fastapi.testclient import TestClient
from app.main import app, create_user_session

@pytest.fixture
def client():
    return TestClient(app)

def test_admin_can_access_biometric_audit_logs(client):
    admin_tok, _ = create_user_session({"id": 1, "username": "admin", "role": "admin"})
    response = client.get("/admin/biometric-audit-logs", headers={"Authorization": f"Bearer {admin_tok}"})
    assert response.status_code == 200
    data = response.json()
    assert "audit_logs" in data
    assert isinstance(data["audit_logs"], list)

def test_teacher_cannot_access_biometric_audit_logs(client):
    teacher_tok, _ = create_user_session({"id": 2, "username": "faculty_user", "role": "teacher"})
    response = client.get("/admin/biometric-audit-logs", headers={"Authorization": f"Bearer {teacher_tok}"})
    assert response.status_code == 403

def test_student_cannot_access_biometric_audit_logs(client):
    student_tok, _ = create_user_session({"id": 3, "username": "student_user", "role": "student"})
    response = client.get("/admin/biometric-audit-logs", headers={"Authorization": f"Bearer {student_tok}"})
    assert response.status_code == 403

def test_visitor_cannot_access_biometric_audit_logs(client):
    visitor_tok, _ = create_user_session({"id": 4, "username": "visitor_user", "role": "others"})
    response = client.get("/admin/biometric-audit-logs", headers={"Authorization": f"Bearer {visitor_tok}"})
    assert response.status_code == 403

def test_unauthenticated_cannot_access_biometric_audit_logs(client):
    response = client.get("/admin/biometric-audit-logs")
    assert response.status_code == 401
