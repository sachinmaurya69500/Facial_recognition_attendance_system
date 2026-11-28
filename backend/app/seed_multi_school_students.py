"""
Seed Multi-School Student Cohorts for Multi-Batch Attendance Testing.
Populates students across all 4 university schools and faculties:
1. School of Technology, Communication and Management
2. School of Indology
3. School of Humanities, Social Sciences and Foundation Courses
4. School of Biological Sciences and Sustainability
"""

import numpy as np
import logging
from app.database import get_db_connection
from app.main import password_hash

logger = logging.getLogger("seed_multi_school")
logging.basicConfig(level=logging.INFO)

def generate_unit_embedding(seed_val: int) -> list[float]:
    """Generate deterministic 512-D unit vector."""
    rng = np.random.RandomState(seed_val)
    vec = rng.randn(512).astype(np.float32)
    vec /= np.linalg.norm(vec)
    return vec.tolist()

FIRST_NAMES = [
    "Aarav", "Aditi", "Aditya", "Akash", "Ananya", "Aniket", "Anjali", "Arjun", "Ayush", "Bhavna",
    "Chetan", "Deepak", "Deepika", "Devendra", "Divya", "Gaurav", "Gayatri", "Harsh", "Ishaan", "Ishita",
    "Kalyani", "Karan", "Kavita", "Krishna", "Madhav", "Manish", "Meera", "Mohit", "Naveen", "Neha",
    "Nikhil", "Pooja", "Pradeep", "Pranav", "Pratibha", "Priya", "Rahul", "Rajesh", "Ritu", "Rohan",
    "Rohit", "Sakshi", "Sameer", "Sanjay", "Sarita", "Shalini", "Shivam", "Shruti", "Siddharth", "Sneha",
    "Sourabh", "Suman", "Sunil", "Suraj", "Suresh", "Swati", "Tanmay", "Umesh", "Varun", "Vikas",
    "Vikram", "Vishal", "Vivek", "Yash", "Yogesh"
]

LAST_NAMES = [
    "Acharya", "Agrawal", "Bhatt", "Chauhan", "Choudhary", "Dubey", "Dwivedi", "Garg", "Gupta", "Jha",
    "Joshi", "Kapoor", "Kashyap", "Kumar", "Mishra", "Mukherjee", "Nair", "Pandey", "Patel", "Prasad",
    "Rao", "Rathore", "Reddy", "Saxena", "Sen", "Sharma", "Shukla", "Singh", "Soni", "Srivastava",
    "Tiwari", "Tripathi", "Upadhyay", "Varma", "Verma", "Vyas", "Yadav"
]

FATHER_NAMES = [
    "Rameshwar", "Mahendra", "Surendra", "Dharmendra", "Harish", "Brijesh", "Rajendra", "Gopal",
    "Devidas", "Satyanarayan", "Kailash", "Dinesh", "Subhash", "Vijay", "Ashok", "Jagdish"
]

SECTIONS_CONFIG = [
    # (section_id, count, prefix, roll_prefix, seed_base)
    # School of Technology, Communication and Management
    (33, 20, "STU-MTH", "24MTH", 1000),      # Dept of Mathematics
    (73, 25, "STU-JMC", "24JMC", 1100),      # Dept of Journalism & Mass Communication
    # School of Indology
    (225, 30, "STU-YOG", "24YOG", 1200),     # Dept of Yoga: B.Sc. Yogic Science
    (241, 25, "STU-MYOG", "24MYOG", 1300),   # Dept of Yoga: M.A. Yoga
    (289, 25, "STU-SKT", "24SKT", 1400),     # Dept of Vedic Studies & Sanskrit
    (313, 25, "STU-HND", "24HND", 1500),     # Dept of Hindi
    (337, 20, "STU-MUS", "24MUS", 1600),     # Dept of Indian Classical Music
    # School of Humanities, Social Sciences and Foundation Courses
    (113, 25, "STU-ENG", "24ENG", 1700),     # Dept of English
    (121, 25, "STU-BED", "24BED", 1800),     # Dept of Education
    (145, 25, "STU-PSY", "24PSY", 1900),     # Dept of Psychology
    (185, 25, "STU-LIF", "24LIF", 2000),     # Dept of Life Management
    # School of Biological Sciences and Sustainability
    (105, 25, "STU-RUR1", "24RUR1", 2100),   # Dept of Rural Studies Sem 1
    (107, 25, "STU-RUR3", "24RUR3", 2200),   # Dept of Rural Studies Sem 3
]

def seed_multi_school_students():
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            total_added = 0
            for sec_id, count, prefix, roll_prefix, seed_base in SECTIONS_CONFIG:
                cur.execute("SELECT school, faculty, department, program, semester FROM academic_sections WHERE id = %s", (sec_id,))
                sec = cur.fetchone()
                if not sec:
                    logger.warning(f"Section {sec_id} not found, skipping...")
                    continue

                for i in range(1, count + 1):
                    sid = f"{prefix}-{i:03d}"
                    fname = FIRST_NAMES[(seed_base + i * 3) % len(FIRST_NAMES)]
                    lname = LAST_NAMES[(seed_base + i * 7) % len(LAST_NAMES)]
                    fullname = f"{fname} {lname}"
                    email = f"{fname.lower()}.{lname.lower()}{i}@dsvv.ac.in"
                    phone = f"+91 98{seed_base % 90 + 10:02d} {i:05d}"
                    dob = f"200{2 + (i % 3)}-{(i % 12) + 1:02d}-{(i % 27) + 1:02d}"
                    roll = f"{roll_prefix}{i:03d}"
                    father = f"{FATHER_NAMES[(seed_base + i) % len(FATHER_NAMES)]} {lname}"
                    gpa = f"{3.2 + (i % 8) * 0.1:.2f}"
                    emb = generate_unit_embedding(seed_base + i)

                    cur.execute("""
                        INSERT INTO students (
                            student_id, name, email, phone, date_of_birth, program, semester,
                            department, gpa, enrollment_year, section_id, roll_number, father_name
                        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, '2024', %s, %s, %s)
                        ON CONFLICT (student_id) DO UPDATE SET
                            name=EXCLUDED.name, email=EXCLUDED.email, phone=EXCLUDED.phone,
                            date_of_birth=EXCLUDED.date_of_birth, program=EXCLUDED.program,
                            semester=EXCLUDED.semester, department=EXCLUDED.department,
                            section_id=EXCLUDED.section_id, roll_number=EXCLUDED.roll_number,
                            father_name=EXCLUDED.father_name;
                    """, (sid, fullname, email, phone, dob, sec["program"], sec["semester"], sec["department"], gpa, sec_id, roll, father))

                    # Student login user
                    cur.execute("""
                        INSERT INTO users (username, password_hash, role, student_id, display_name, email, phone, father_name, date_of_birth)
                        VALUES (%s, %s, 'student', %s, %s, %s, %s, %s, %s)
                        ON CONFLICT (username) DO UPDATE SET
                            display_name=EXCLUDED.display_name, email=EXCLUDED.email, phone=EXCLUDED.phone,
                            father_name=EXCLUDED.father_name, date_of_birth=EXCLUDED.date_of_birth;
                    """, (sid, password_hash(str(dob)), sid, fullname, email, phone, father, dob))

                    # Biometric embedding
                    emb_str = f"[{','.join(f'{x:.6f}' for x in emb)}]"
                    cur.execute("""
                        INSERT INTO student_embeddings (student_id, embedding)
                        VALUES (%s, %s::vector(512))
                        ON CONFLICT (student_id) DO UPDATE SET embedding=EXCLUDED.embedding;
                    """, (sid, emb_str))

                    total_added += 1

            conn.commit()
            logger.info(f"Successfully seeded {total_added} students across multi-school sections.")
            return total_added
    finally:
        conn.close()

if __name__ == "__main__":
    seed_multi_school_students()
