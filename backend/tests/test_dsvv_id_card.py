import pytest
from fastapi.testclient import TestClient
from app.main import app, build_dsvv_id_card_data

client = TestClient(app)

def test_build_dsvv_id_card_data_student():
    row = {
        "id": 101,
        "student_id": "21083015",
        "roll_number": "21083015",
        "program": "M.A. in Human Consciousness & Yogic Science",
        "student_department": "Department of Yogic Science",
        "enrollment_year": "2021",
        "student_dob": "2000-05-12",
        "father_name": "Rajesh Sharma",
        "enrollment_number": "DSVV/EN/21/00314",
    }
    card = build_dsvv_id_card_data(row, "student", "Anjali Sharma", "/student-photos/anjali.jpg")
    assert card["title_hindi"] == "देव संस्कृति विश्वविद्यालय"
    assert card["title_english"] == "DEV SANSKRITI VISHWAVIDYALAYA"
    assert card["badge_title"] == "IDENTITY CARD"
    assert card["motto"] == "ज्ञानं ब्रह्म"
    assert card["name"] == "Anjali Sharma"
    labels = {f["label"]: f["value"] for f in card["fields"]}
    assert labels["NAME"] == "Anjali Sharma"
    assert labels["FATHER'S NAME"] == "Rajesh Sharma"
    assert "M.A. in Human Consciousness & Yogic Science" in labels["COURSE"]
    assert labels["ROLL NO"] == "21083015"
    assert labels["ENROLL NO"] == "DSVV/EN/21/00314"
    assert labels["DOB"] == "12.05.2000"
    assert labels["VALIDITY"] == "2021 - 2023"

def test_build_dsvv_id_card_data_teacher():
    row = {
        "id": 42,
        "username": "dr_sharma",
        "user_designation": "Professor & Head",
        "section_faculty": "Faculty of Technology and Management",
        "user_dob": "1980-08-15",
    }
    card = build_dsvv_id_card_data(row, "teacher", "Dr. Rajesh Sharma", None)
    assert card["badge_title"] == "FACULTY IDENTITY CARD"
    labels = {f["label"]: f["value"] for f in card["fields"]}
    assert labels["NAME"] == "Dr. Rajesh Sharma"
    assert labels["DESIGNATION"] == "Professor & Head"
    assert labels["FACULTY ID"] == "dr_sharma"

def test_build_dsvv_id_card_data_visitor():
    row = {
        "id": 99,
        "visitor_id": "VIS-2026-0042",
        "purpose_of_visit": "Campus Guest Lecture",
        "identification_number_masked": "Aadhaar •••• 9876",
        "expected_check_in": "2026-11-05",
        "expected_check_out": "2026-11-06",
    }
    card = build_dsvv_id_card_data(row, "others", "Vipul Verma", None)
    assert card["badge_title"] == "VISITOR IDENTITY PASS"
    labels = {f["label"]: f["value"] for f in card["fields"]}
    assert labels["NAME"] == "Vipul Verma"
    assert labels["PURPOSE"] == "Campus Guest Lecture"
    assert labels["VISITOR ID"] == "VIS-2026-0042"
    assert labels["VALIDITY"] == "05.11.2026 - 06.11.2026"

def test_build_dsvv_id_card_data_future_role():
    row = {
        "id": 500,
        "username": "researcher_01",
        "student_department": "School of Ancient Indian Sciences",
    }
    card = build_dsvv_id_card_data(row, "researcher", "Dr. Aryan Dev", None)
    assert card["badge_title"] == "RESEARCHER IDENTITY CARD"
    labels = {f["label"]: f["value"] for f in card["fields"]}
    assert labels["NAME"] == "Dr. Aryan Dev"
    assert labels["ROLE"] == "Researcher"
