"""Tests for classroom group photo attendance batch uploads up to 10 photos."""
import io
import json
import pytest
from PIL import Image
from fastapi.testclient import TestClient

from app.main import app
from app.session_manager import create_user_session
from app.database import get_db_connection


@pytest.fixture
def client():
    return TestClient(app)


def create_test_image(size=(120, 120), color=(100, 150, 200)):
    buf = io.BytesIO()
    img = Image.new("RGB", size, color=color)
    img.save(buf, format="JPEG")
    return buf.getvalue()


def test_process_group_attendance_up_to_10_photos(client):
    # Retrieve a valid teacher user and active session from DB
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT s.session_id, s.teacher_id, s.section_id, u.username, u.email, u.display_name
                FROM attendance_sessions s
                JOIN users u ON u.id = s.teacher_id
                WHERE s.status IN ('DRAFT', 'ACTIVE')
                ORDER BY s.created_at DESC
                LIMIT 1
            """)
            row = cur.fetchone()
    finally:
        conn.close()

    assert row is not None, "At least one active or draft attendance session must exist in DB"
    session_id = row["session_id"]
    section_id = row["section_id"]
    teacher_id = row["teacher_id"]

    token, _ = create_user_session({
        "id": teacher_id,
        "sub": teacher_id,
        "username": row["username"],
        "email": row["email"],
        "role": "teacher",
        "display_name": row["display_name"],
    })

    # Prepare 10 photos
    img_bytes = create_test_image()
    files = [("files", (f"classroom_photo_{i}.jpg", img_bytes, "image/jpeg")) for i in range(10)]

    response = client.post(
        "/process-group-attendance",
        headers={"Authorization": f"Bearer {token}"},
        data={
            "session_id": session_id,
            "section_id": section_id,
            "program": "General",
            "semester": "All",
        },
        files=files,
    )

    assert response.status_code == 200, f"Expected 200 but got {response.status_code}: {response.text}"
    data = response.json()
    assert data["session_id"] == session_id
    assert data["status"] == "COMPLETED"
    assert len(data["photos"]) == 10


def test_process_group_attendance_exceeding_10_photos_rejected(client):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT s.session_id, s.teacher_id, s.section_id, u.username, u.email, u.display_name
                FROM attendance_sessions s
                JOIN users u ON u.id = s.teacher_id
                WHERE s.status IN ('DRAFT', 'ACTIVE')
                ORDER BY s.created_at DESC
                LIMIT 1
            """)
            row = cur.fetchone()
    finally:
        conn.close()

    assert row is not None
    token, _ = create_user_session({
        "id": row["teacher_id"],
        "sub": row["teacher_id"],
        "username": row["username"],
        "email": row["email"],
        "role": "teacher",
        "display_name": row["display_name"],
    })

    img_bytes = create_test_image()
    # 11 files should be rejected
    files = [("files", (f"classroom_photo_{i}.jpg", img_bytes, "image/jpeg")) for i in range(11)]

    response = client.post(
        "/process-group-attendance",
        headers={"Authorization": f"Bearer {token}"},
        data={
            "session_id": row["session_id"],
            "section_id": row["section_id"],
            "program": "General",
            "semester": "All",
        },
        files=files,
    )

    assert response.status_code == 422
    assert "between 1 and 10" in response.text
