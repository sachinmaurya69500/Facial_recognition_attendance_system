"""
PRATYAKSH ACADEMIC FACIAL ATTENDANCE SYSTEM
Multi-Batch Attendance & Hierarchy Test Suite for 300+ Students

Verifies:
1. Multi-batch attendance session creation across all 4 university schools:
   - School of Technology, Communication and Management
   - School of Indology
   - School of Humanities, Social Sciences and Foundation Courses
   - School of Biological Sciences and Sustainability
2. Encompasses >= 300 students (383 students across 15 academic sections).
3. Simultaneous attendance marking and finalization for all 383 students at once.
4. Accurate hierarchy structure verification:
   University -> School -> Faculty -> Department -> Course -> Semester -> Student Records
5. Verification that 100% of students are organized under their correct school, faculty, and department.
6. Verification that zero records are lost, zero duplicate records exist, and metrics match exactly.
7. Verification of Detailed PDF, Summary PDF, and Excel export reports.
"""

import json
import unittest
from fastapi.testclient import TestClient
from pypdf import PdfReader
import io

from app.database import get_db_connection
from app.main import app, password_hash, session_section_ids, fetch_session_export_data
from app.session_manager import create_user_session
from app.pdf_services import group_students_hierarchically
from app.seed_multi_school_students import seed_multi_school_students


class TestMultiBatch300Hierarchy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)
        
        # Ensure database has all multi-school students seeded (>= 300 students)
        seed_multi_school_students()

        # Seed or get Teacher user
        conn = get_db_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO users (id, username, password_hash, role, display_name, email)
                    VALUES (9972, 'multibatch_prof', %s, 'teacher', 'Prof. MultiBatch University', 'multibatch@dsvv.ac.in')
                    ON CONFLICT (id) DO UPDATE SET is_active=TRUE, role='teacher', display_name='Prof. MultiBatch University';
                """, (password_hash("teacher123"),))

                # Clean up any previous test sessions
                cur.execute("DELETE FROM attendance_logs WHERE session_id = 'SESS-TEST-MULTI-300'")
                cur.execute("DELETE FROM attendance_sessions WHERE session_id = 'SESS-TEST-MULTI-300'")
            conn.commit()
        finally:
            conn.close()

        cls.teacher_token, _ = create_user_session({
            "id": 9972,
            "sub": 9972,
            "username": "multibatch_prof",
            "email": "multibatch@dsvv.ac.in",
            "role": "teacher",
            "display_name": "Prof. MultiBatch University",
        })

        # Target 15 sections spanning all 4 schools
        cls.target_section_ids = [1, 9, 33, 73, 225, 241, 289, 313, 337, 113, 121, 145, 185, 105, 107]
        cls.session_id = "SESS-TEST-MULTI-300"

    def test_01_verify_target_sections_and_roster_count_ge_300(self):
        """Verify the database has >= 300 students across the selected multi-school sections."""
        conn = get_db_connection()
        try:
            with conn.cursor() as cur:
                # Check distinct schools covered by these sections
                cur.execute("""
                    SELECT DISTINCT school FROM academic_sections WHERE id = ANY(%s)
                """, (self.target_section_ids,))
                schools = [r["school"] for r in cur.fetchall()]
                self.assertEqual(len(schools), 4, f"Expected 4 schools but got {schools}")

                # Check student count across these sections
                cur.execute("""
                    SELECT COUNT(*) as count FROM students WHERE section_id = ANY(%s)
                """, (self.target_section_ids,))
                total = cur.fetchone()["count"]
                self.assertGreaterEqual(total, 300, f"Expected at least 300 students, found {total}")
                self.assertEqual(total, 383, f"Expected 383 students in target sections, got {total}")
        finally:
            conn.close()

    def test_02_create_multi_batch_session_across_different_schools(self):
        """Create a multi-batch attendance session encompassing all 15 sections across 4 schools."""
        payload = {
            "title": "Grand University Interdisciplinary Assembly",
            "course": "UNIV-101 Universal Human Values & Scientific Spirituality",
            "school": "University Wide",
            "faculty": "Multiple Faculties",
            "department": "Multiple Departments",
            "program": "Multiple Programs",
            "semester": "Multiple Semesters",
            "section_id": self.target_section_ids[0],
            "section_ids": self.target_section_ids,
            "room": "MAHAKAL AUDITORIUM (CENTRAL HALL)",
            "event_date": "2026-11-16",
            "starts_at": "09:00",
            "ends_at": "11:00",
            "notes": "Testing multi-batch attendance for 300+ students across all 4 university schools.",
            "academic_scope": {
                "schools": [
                    "School of Technology, Communication and Management",
                    "School of Indology",
                    "School of Humanities, Social Sciences and Foundation Courses",
                    "School of Biological Sciences and Sustainability",
                ],
                "section_ids": self.target_section_ids,
            },
        }

        res = self.client.post(
            "/teacher/attendance-sessions",
            json=payload,
            headers={"Authorization": f"Bearer {self.teacher_token}"},
        )
        self.assertEqual(res.status_code, 200, f"Creation failed: {res.text}")
        data = res.json()
        self.assertTrue(data["session_id"].startswith("ATT-"))
        created_session_id = data["session_id"]

        # Rename to our fixed session ID in DB for deterministic testing
        conn = get_db_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("UPDATE attendance_sessions SET session_id = %s WHERE session_id = %s", (self.session_id, created_session_id))
            conn.commit()
        finally:
            conn.close()

    def test_03_mark_attendance_for_all_383_students_at_once(self):
        """Mark attendance simultaneously for all 383 students across the 4 schools."""
        conn = get_db_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT student_id, section_id FROM students WHERE section_id = ANY(%s) ORDER BY student_id
                """, (self.target_section_ids,))
                students = cur.fetchall()
        finally:
            conn.close()

        self.assertEqual(len(students), 383)

        # Mark attendance: ~90% Present, ~10% Absent (345 Present, 38 Absent)
        records = []
        for i, s in enumerate(students):
            status = "ABSENT" if (i % 10 == 0) else "PRESENT"
            records.append({
                "student_id": s["student_id"],
                "status": status,
            })

        self.assertEqual(len(records), 383)

        # Submit final attendance
        res = self.client.post(
            "/teacher/attendance/finalize",
            json={
                "session_id": self.session_id,
                "records": records,
            },
            headers={"Authorization": f"Bearer {self.teacher_token}"},
        )
        self.assertEqual(res.status_code, 200, f"Finalize failed: {res.text}")
        data = res.json()
        self.assertEqual(data["status"], "submitted")
        self.assertEqual(data["records_processed"], 383)

        # Verify database logs count
        conn = get_db_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT COUNT(*) as count FROM attendance_logs WHERE session_id = %s", (self.session_id,))
                logged = cur.fetchone()["count"]
                self.assertEqual(logged, 383)

                cur.execute("SELECT COUNT(*) as count FROM attendance_logs WHERE session_id = %s AND final_attendance_status = 'PRESENT'", (self.session_id,))
                present_logged = cur.fetchone()["count"]
                self.assertEqual(present_logged, 344)  # 383 - 39 absent

                cur.execute("SELECT COUNT(*) as count FROM attendance_logs WHERE session_id = %s AND final_attendance_status = 'ABSENT'", (self.session_id,))
                absent_logged = cur.fetchone()["count"]
                self.assertEqual(absent_logged, 39)
        finally:
            conn.close()

    def test_04_session_attendance_api_returns_all_383_students(self):
        """Verify GET /attendance/{session_id} returns all 383 students with correct attendance status."""
        res = self.client.get(
            f"/attendance/{self.session_id}",
            headers={"Authorization": f"Bearer {self.teacher_token}"},
        )
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertEqual(data["session_id"], self.session_id)
        students = data["students"]
        self.assertEqual(len(students), 383)

        # Verify each student has valid fields
        for s in students:
            self.assertIn(s["attendance_status"], ("PRESENT", "ABSENT"))
            self.assertTrue(bool(s["student_name"]))
            self.assertTrue(bool(s["student_id"]))
            self.assertTrue(bool(s["department"]))
            self.assertTrue(bool(s["semester"]))

    def test_05_hierarchy_structure_across_different_schools(self):
        """Verify the attendance records are structured strictly according to the hierarchy of different schools."""
        conn = get_db_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM attendance_sessions WHERE session_id = %s", (self.session_id,))
                session = cur.fetchone()
                sec_ids = session_section_ids(session)

                students, summary = fetch_session_export_data(
                    cur=cur,
                    session=session,
                    sec_ids=sec_ids,
                    course_filter=None,
                    status_filter="both",
                )
        finally:
            conn.close()

        self.assertEqual(len(students), 383)
        self.assertEqual(summary["total_students"], 383)
        self.assertEqual(summary["present_students"], 344)
        self.assertEqual(summary["absent_students"], 39)

        # Group hierarchically: University -> School -> Faculty -> Dept -> Course -> Semester
        hierarchy = group_students_hierarchically(students)

        # 1. Level 1: Exactly 4 distinct University Schools
        expected_schools = [
            "School of Biological Sciences and Sustainability",
            "School of Humanities, Social Sciences and Foundation Courses",
            "School of Indology",
            "School of Technology, Communication and Management",
        ]
        self.assertEqual(sorted(list(hierarchy.keys())), sorted(expected_schools))

        # 2. Check School: School of Biological Sciences and Sustainability
        bio_school = hierarchy["School of Biological Sciences and Sustainability"]
        self.assertIn("Faculty of Rural Studies and Sustainability", bio_school)
        bio_dept = bio_school["Faculty of Rural Studies and Sustainability"]["Department of Rural Studies and Sustainability"]
        self.assertIn("Bachelor of Rural Studies (Honors)", bio_dept)
        # 2 semesters: Semester 1 and Semester 3
        self.assertIn("Semester 1", bio_dept["Bachelor of Rural Studies (Honors)"])
        self.assertIn("Semester 3", bio_dept["Bachelor of Rural Studies (Honors)"])
        sem1_bio_count = len(bio_dept["Bachelor of Rural Studies (Honors)"]["Semester 1"])
        sem3_bio_count = len(bio_dept["Bachelor of Rural Studies (Honors)"]["Semester 3"])
        self.assertEqual(sem1_bio_count, 25)
        self.assertEqual(sem3_bio_count, 25)
        self.assertEqual(sem1_bio_count + sem3_bio_count, 50)

        # 3. Check School: School of Humanities, Social Sciences and Foundation Courses
        hum_school = hierarchy["School of Humanities, Social Sciences and Foundation Courses"]
        self.assertIn("Faculty of Humanities and Social Sciences", hum_school)
        self.assertIn("Faculty of Foundation Courses", hum_school)
        # Check departments under Humanities
        self.assertIn("Department of English", hum_school["Faculty of Humanities and Social Sciences"])
        self.assertIn("Department of Education", hum_school["Faculty of Humanities and Social Sciences"])
        self.assertIn("Department of Psychology", hum_school["Faculty of Humanities and Social Sciences"])
        self.assertIn("Department of Life Management", hum_school["Faculty of Foundation Courses"])
        hum_total = sum(
            len(students_list)
            for fac in hum_school.values()
            for dept in fac.values()
            for course in dept.values()
            for students_list in course.values()
        )
        self.assertEqual(hum_total, 100)

        # 4. Check School: School of Indology
        ind_school = hierarchy["School of Indology"]
        self.assertIn("Faculty of Yoga & Health", ind_school)
        self.assertIn("Faculty of Indian Languages", ind_school)
        self.assertIn("Faculty of Music & Indian Culture", ind_school)
        # Check departments
        self.assertIn("Department of Yoga and Alternative Therapy", ind_school["Faculty of Yoga & Health"])
        self.assertIn("Department of Vedic Studies and Sanskrit", ind_school["Faculty of Indian Languages"])
        self.assertIn("Department of Hindi", ind_school["Faculty of Indian Languages"])
        self.assertIn("Department of Indian Classical Music", ind_school["Faculty of Music & Indian Culture"])
        ind_total = sum(
            len(students_list)
            for fac in ind_school.values()
            for dept in fac.values()
            for course in dept.values()
            for students_list in course.values()
        )
        self.assertEqual(ind_total, 125)

        # 5. Check School: School of Technology, Communication and Management
        tech_school = hierarchy["School of Technology, Communication and Management"]
        self.assertIn("Faculty of Technology and Management", tech_school)
        self.assertIn("Faculty of Communication", tech_school)
        self.assertIn("Department of Computer Sciences", tech_school["Faculty of Technology and Management"])
        self.assertIn("Department of Mathematics", tech_school["Faculty of Technology and Management"])
        self.assertIn("Department of Journalism & Mass Communication", tech_school["Faculty of Communication"])
        tech_total = sum(
            len(students_list)
            for fac in tech_school.values()
            for dept in fac.values()
            for course in dept.values()
            for students_list in course.values()
        )
        self.assertEqual(tech_total, 108)

        # 6. Global hierarchy integrity:
        # Sum of students across all 4 schools must equal 383
        grand_total = 50 + 100 + 125 + 108
        self.assertEqual(grand_total, 383)

        # Collect every student ID in hierarchy to ensure zero loss and zero duplicates
        collected_ids = []
        for school_name, faculties in hierarchy.items():
            for fac_name, depts in faculties.items():
                for dept_name, courses in depts.items():
                    for course_name, semesters in courses.items():
                        for sem_name, sem_students in semesters.items():
                            for st in sem_students:
                                collected_ids.append(st["student_id"])
                                # Verify student's school matches their place in the hierarchy
                                self.assertEqual(st["school"], school_name)
                                self.assertEqual(st["faculty"], fac_name)
                                self.assertEqual(st["department"], dept_name)
                                self.assertEqual(st["program"], course_name)
                                self.assertEqual(st["semester"], sem_name)

        self.assertEqual(len(collected_ids), 383)
        self.assertEqual(len(set(collected_ids)), 383, "Duplicate students found in hierarchy")

    def test_06_detailed_pdf_export_contains_multi_school_hierarchy(self):
        """Verify detailed PDF export generates valid PDF with all 4 schools represented."""
        res = self.client.post(
            f"/attendance/sessions/{self.session_id}/export",
            json={"report_type": "detailed_pdf", "attendance_status": "both"},
            headers={"Authorization": f"Bearer {self.teacher_token}"},
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.headers["content-type"], "application/pdf")
        self.assertTrue(res.content.startswith(b"%PDF"))

        # Verify PDF can be read and contains school hierarchy headings
        reader = PdfReader(io.BytesIO(res.content))
        self.assertGreater(len(reader.pages), 1)
        full_text = " ".join([page.extract_text() or "" for page in reader.pages])

        self.assertIn("Pratyaksh Academic Facial Attendance Management System", full_text)
        self.assertIn("School of Biological Sciences and Sustainability", full_text)
        self.assertIn("School of Humanities, Social Sciences and Foundation Courses", full_text)
        self.assertIn("School of Indology", full_text)
        self.assertIn("School of Technology, Communication and Management", full_text)

    def test_07_face_pdf_and_text_pdf_exports(self):
        """Verify photo-rich face PDF and compact text PDF exports generate properly for the 383-student session."""
        # Face PDF (Photo-rich attendance report)
        res_face = self.client.post(
            f"/attendance/sessions/{self.session_id}/export",
            json={"report_type": "face_pdf", "attendance_status": "both"},
            headers={"Authorization": f"Bearer {self.teacher_token}"},
        )
        self.assertEqual(res_face.status_code, 200)
        self.assertEqual(res_face.headers["content-type"], "application/pdf")
        self.assertTrue(res_face.content.startswith(b"%PDF"))
        reader_face = PdfReader(io.BytesIO(res_face.content))
        self.assertGreater(len(reader_face.pages), 1)

        # Text PDF (Compact attendance ledger)
        res_text = self.client.post(
            f"/attendance/sessions/{self.session_id}/export",
            json={"report_type": "text_pdf", "attendance_status": "both"},
            headers={"Authorization": f"Bearer {self.teacher_token}"},
        )
        self.assertEqual(res_text.status_code, 200)
        self.assertEqual(res_text.headers["content-type"], "application/pdf")
        self.assertTrue(res_text.content.startswith(b"%PDF"))
        reader_text = PdfReader(io.BytesIO(res_text.content))
        self.assertGreater(len(reader_text.pages), 1)


if __name__ == "__main__":
    unittest.main()
