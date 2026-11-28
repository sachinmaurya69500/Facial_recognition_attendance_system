import unittest
from fastapi.testclient import TestClient
from app.main import app, get_db_connection, password_hash, DEFAULT_STUDENT_PASSWORD, cache_delete_pattern
from app.session_manager import create_user_session

client = TestClient(app)

class TestStudentEnrollmentFatherName(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.admin_token, _ = create_user_session({"id": 1, "username": "admin", "role": "admin"})
        conn = get_db_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO students (student_id, name, father_name, email, phone, program, department, semester)
                    VALUES ('TEST-FATHER-01', 'Arjun Kumar', 'Ramesh Kumar', 'arjun@dsvv.ac.in', '+91 9111122222', 'B.Tech CSE', 'Computer Science', 'Semester 4')
                    ON CONFLICT (student_id) DO UPDATE SET 
                        name=EXCLUDED.name,
                        father_name=EXCLUDED.father_name
                """)
                cur.execute("""
                    INSERT INTO users (username, password_hash, role, student_id, display_name, email, father_name)
                    VALUES ('TEST-FATHER-01', %s, 'student', 'TEST-FATHER-01', 'Arjun Kumar', 'arjun@dsvv.ac.in', 'Ramesh Kumar')
                    ON CONFLICT (username) DO UPDATE SET
                        father_name=EXCLUDED.father_name
                """, (password_hash(DEFAULT_STUDENT_PASSWORD),))
            conn.commit()
        finally:
            conn.close()

    @classmethod
    def tearDownClass(cls):
        conn = get_db_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM users WHERE username = 'TEST-FATHER-01'")
                cur.execute("DELETE FROM students WHERE student_id = 'TEST-FATHER-01'")
            conn.commit()
        finally:
            conn.close()

    def setUp(self):
        cache_delete_pattern("student:TEST-FATHER-01:*")
        cache_delete_pattern("students:list:*")
        conn = get_db_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("UPDATE students SET father_name = 'Ramesh Kumar' WHERE student_id = 'TEST-FATHER-01'")
                cur.execute("UPDATE users SET father_name = 'Ramesh Kumar' WHERE student_id = 'TEST-FATHER-01'")
            conn.commit()
        finally:
            conn.close()

    def test_01_get_student_detail_contains_father_name(self):
        headers = {"Authorization": f"Bearer {self.admin_token}"}

        res = client.get("/students/TEST-FATHER-01", headers=headers)
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertEqual(data.get("father_name"), "Ramesh Kumar")

    def test_02_list_students_contains_father_name(self):
        headers = {"Authorization": f"Bearer {self.admin_token}"}

        res = client.get("/students?search=TEST-FATHER-01", headers=headers)
        self.assertEqual(res.status_code, 200)
        items = res.json().get("students", [])
        matched = [s for s in items if s.get("student_id") == "TEST-FATHER-01"]
        self.assertTrue(len(matched) > 0)
        self.assertEqual(matched[0].get("father_name"), "Ramesh Kumar")

    def test_03_patch_admin_student_updates_father_name(self):
        headers = {"Authorization": f"Bearer {self.admin_token}"}

        res = client.patch("/admin/students/TEST-FATHER-01", json={
            "name": "Arjun Kumar",
            "father_name": "Suresh Kumar",
            "email": "arjun@dsvv.ac.in",
            "phone": "+91 9111122222",
            "program": "B.Tech CSE",
            "department": "Computer Science",
            "semester": "Semester 4"
        }, headers=headers)
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json().get("father_name"), "Suresh Kumar")

        # Verify detail reflects updated father_name
        detail = client.get("/students/TEST-FATHER-01", headers=headers).json()
        self.assertEqual(detail.get("father_name"), "Suresh Kumar")

    def test_04_student_profile_and_id_card_reflect_father_name(self):
        stu_login = client.post("/auth/login", json={
            "username": "TEST-FATHER-01",
            "password": DEFAULT_STUDENT_PASSWORD,
            "role": "student"
        })
        self.assertEqual(stu_login.status_code, 200)
        stu_token = stu_login.json()["access_token"]
        headers = {"Authorization": f"Bearer {stu_token}"}

        # Student self profile endpoint
        prof_res = client.get("/student/profile", headers=headers)
        self.assertEqual(prof_res.status_code, 200)
        self.assertEqual(prof_res.json()["profile"].get("father_name"), "Ramesh Kumar")

        # Digital ID card via my-qr endpoint
        qr_res = client.get("/connections/my-qr", headers=headers)
        self.assertEqual(qr_res.status_code, 200)
        card = qr_res.json().get("id_card", {})
        fields = {f["label"]: f["value"] for f in card.get("fields", [])}
        self.assertEqual(fields.get("FATHER'S NAME"), "Ramesh Kumar")

if __name__ == "__main__":
    unittest.main()
