import uuid
import pytest
from fastapi.testclient import TestClient
from app.main import app, token_for, get_db_connection


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def sample_users():
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id, username, role FROM users WHERE role = 'admin' LIMIT 1")
            admin = cur.fetchone()
            cur.execute("SELECT id, username, role FROM users WHERE role = 'teacher' LIMIT 1")
            teacher = cur.fetchone()
            cur.execute("SELECT id, username, role FROM users WHERE role = 'student' LIMIT 1")
            student = cur.fetchone()
            return {"admin": admin, "teacher": teacher, "student": student}
    finally:
        conn.close()


@pytest.fixture
def admin_headers(sample_users):
    u = sample_users["admin"]
    token = token_for({"id": u["id"], "username": u["username"], "role": "admin"})
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def teacher_headers(sample_users):
    u = sample_users["teacher"]
    token = token_for({"id": u["id"], "username": u["username"], "role": "teacher"})
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def student_headers(sample_users):
    u = sample_users["student"]
    token = token_for({"id": u["id"], "username": u["username"], "role": "student"})
    return {"Authorization": f"Bearer {token}"}


def test_alert_options(client, admin_headers, student_headers):
    # Student cannot access admin alert options
    res_student = client.get("/admin/alerts/options", headers=student_headers)
    assert res_student.status_code == 403

    # Admin can access alert options
    res = client.get("/admin/alerts/options", headers=admin_headers)
    assert res.status_code == 200
    data = res.json()
    assert "levels" in data
    assert len(data["levels"]) == 4

    levels = data["levels"]
    keys = [l["key"] for l in levels]
    assert keys == ["CRITICAL", "HIGH", "MEDIUM", "LOW"]
    assert levels[0]["priority"] == 1
    assert levels[3]["priority"] == 4
    assert "categories" in data
    assert "target_types" in data


def test_dispatch_critical_campus_wide_alert(client, admin_headers, student_headers):
    unique_tag = uuid.uuid4().hex[:8]
    title = f"EMERGENCY: Immediate Weather Evacuation Notice - {unique_tag}"
    payload = {
        "level": "CRITICAL",
        "category": "emergency",
        "target_type": "all",
        "title": title,
        "body": "Severe weather alert. All campus buildings must be evacuated immediately to designated storm shelters.",
        "requires_ack": True,
    }
    res = client.post("/admin/alerts/send", json=payload, headers=admin_headers)
    assert res.status_code == 200
    data = res.json()
    assert data["success"] is True
    assert data["level"] == "CRITICAL"
    assert data["requires_ack"] is True
    assert data["sent_to"] >= 1
    alert_id = data["alert_id"]

    # Verify recipient received it and it's marked CRITICAL
    notif_res = client.get("/notifications", headers=student_headers)
    assert notif_res.status_code == 200
    notifs = notif_res.json()["notifications"]
    matched = [n for n in notifs if n["title"] == title]
    assert len(matched) == 1
    item = matched[0]
    assert item["level"] == "CRITICAL"
    assert item["requires_ack"] is True
    assert item["is_read"] is False
    assert item["acknowledged_at"] is None

    # Test acknowledgement
    ack_res = client.post(f"/notifications/{item['id']}/acknowledge", headers=student_headers)
    assert ack_res.status_code == 200
    ack_data = ack_res.json()
    assert ack_data["acknowledged"] is True
    assert ack_data["is_read"] is True
    assert ack_data["acknowledged_at"] is not None

    # Verify history reflects acknowledgement
    hist_res = client.get("/admin/alerts/history", headers=admin_headers)
    assert hist_res.status_code == 200
    hist = hist_res.json()["alerts"]
    hist_matched = [h for h in hist if h["id"] == alert_id]
    assert len(hist_matched) == 1
    assert hist_matched[0]["ack_count"] >= 1


def test_dispatch_targeted_alerts_from_high_to_low(client, admin_headers):
    # 1. High alert to teachers
    high_res = client.post(
        "/admin/alerts/send",
        json={
            "level": "HIGH",
            "category": "attendance",
            "target_type": "role",
            "target_value": "teacher",
            "title": f"URGENT: Outstanding Semester Attendance Submission {uuid.uuid4().hex[:6]}",
            "body": "Final deadline for submission is today at 5:00 PM.",
            "requires_ack": True,
        },
        headers=admin_headers,
    )
    assert high_res.status_code == 200
    assert high_res.json()["level"] == "HIGH"

    # 2. Medium alert to students
    med_res = client.post(
        "/admin/alerts/send",
        json={
            "level": "MEDIUM",
            "category": "academic",
            "target_type": "role",
            "target_value": "student",
            "title": f"NOTICE: Classroom Relocation for Midterms {uuid.uuid4().hex[:6]}",
            "body": "Room 301 is relocated to Hall B for exams.",
            "requires_ack": False,
        },
        headers=admin_headers,
    )
    assert med_res.status_code == 200
    assert med_res.json()["level"] == "MEDIUM"

    # 3. Low alert to individual user
    low_res = client.post(
        "/admin/alerts/send",
        json={
            "level": "LOW",
            "category": "general",
            "target_type": "user",
            "target_value": "admin",
            "title": f"INFO: Annual Cultural Fest Registrations Open {uuid.uuid4().hex[:6]}",
            "body": "All club stalls are open for signups.",
            "requires_ack": False,
        },
        headers=admin_headers,
    )
    assert low_res.status_code == 200
    assert low_res.json()["level"] == "LOW"


def test_invalid_alert_payloads(client, admin_headers):
    # Invalid level
    res = client.post(
        "/admin/alerts/send",
        json={
            "level": "SUPER_DUPER_HIGH",
            "category": "general",
            "target_type": "all",
            "title": "Invalid Level",
            "body": "Should fail",
        },
        headers=admin_headers,
    )
    assert res.status_code == 422

    # Missing title
    res_no_title = client.post(
        "/admin/alerts/send",
        json={
            "level": "CRITICAL",
            "category": "general",
            "target_type": "all",
            "title": "",
            "body": "Has body but no title",
        },
        headers=admin_headers,
    )
    assert res_no_title.status_code == 422


def test_user_search_and_alert_revocation(client, admin_headers):
    # Search users for individual alert targeting
    search_res = client.get("/admin/users/search?q=admin", headers=admin_headers)
    assert search_res.status_code == 200
    users = search_res.json()["users"]
    assert len(users) >= 1
    assert any(u["username"] == "admin" for u in users)

    # Dispatch alert and then revoke it
    dispatch_res = client.post(
        "/admin/alerts/send",
        json={
            "level": "MEDIUM",
            "category": "general",
            "target_type": "all",
            "title": f"TEST: Accidental Alert to be Revoked {uuid.uuid4().hex[:6]}",
            "body": "This was sent accidentally and will be revoked.",
        },
        headers=admin_headers,
    )
    assert dispatch_res.status_code == 200
    alert_id = dispatch_res.json()["alert_id"]

    # Revoke alert
    revoke_res = client.delete(f"/admin/alerts/{alert_id}", headers=admin_headers)
    assert revoke_res.status_code == 200
    assert revoke_res.json()["success"] is True
