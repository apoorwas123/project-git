import sqlite3
from datetime import datetime


DATABASE_NAME = "../resume_screening.db"


# ---------------------------------------
# CONNECT TO DATABASE
# ---------------------------------------

def get_connection():

    connection = sqlite3.connect(
        DATABASE_NAME
    )

    return connection


# ---------------------------------------
# CREATE TABLES
# ---------------------------------------

def create_tables():

    connection = get_connection()

    cursor = connection.cursor()

    # Candidates table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidates (

            candidate_id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT,

            email TEXT,

            phone TEXT,

            resume_file TEXT,

            skills TEXT,

            education TEXT,

            experience TEXT,

            projects TEXT,

            certifications TEXT,

            created_at TEXT
        )
    """)

    # Screening results table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS screening_results (

            result_id INTEGER PRIMARY KEY AUTOINCREMENT,

            candidate_id INTEGER,

            job_title TEXT,

            skill_score REAL,

            semantic_score REAL,

            final_score REAL,

            matched_skills TEXT,

            missing_skills TEXT,

            status TEXT,

            screening_date TEXT,

            FOREIGN KEY(candidate_id)
            REFERENCES candidates(candidate_id)
        )
    """)

    connection.commit()

    connection.close()


# ---------------------------------------
# INSERT CANDIDATE
# ---------------------------------------

def insert_candidate(
    name,
    email,
    phone,
    resume_file,
    skills,
    education,
    experience,
    projects,
    certifications
):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO candidates (
            name,
            email,
            phone,
            resume_file,
            skills,
            education,
            experience,
            projects,
            certifications,
            created_at
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        name,
        email,
        phone,
        resume_file,

        ", ".join(skills),

        ", ".join(education),

        ", ".join(experience),

        ", ".join(projects),

        ", ".join(certifications),

        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    ))

    candidate_id = cursor.lastrowid

    connection.commit()

    connection.close()

    return candidate_id


# ---------------------------------------
# INSERT SCREENING RESULT
# ---------------------------------------

def insert_screening_result(

    candidate_id,
    job_title,
    skill_score,
    semantic_score,
    final_score,
    matched_skills,
    missing_skills,
    status
):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO screening_results (

            candidate_id,
            job_title,
            skill_score,
            semantic_score,
            final_score,
            matched_skills,
            missing_skills,
            status,
            screening_date
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        candidate_id,

        job_title,

        skill_score,

        semantic_score,

        final_score,

        ", ".join(
            matched_skills
        ),

        ", ".join(
            missing_skills
        ),

        status,

        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    ))

    connection.commit()

    connection.close()


# ---------------------------------------
# GET ALL SCREENING RESULTS
# ---------------------------------------

def get_screening_results():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT

            candidates.name,

            candidates.email,

            screening_results.job_title,

            screening_results.skill_score,

            screening_results.semantic_score,

            screening_results.final_score,

            screening_results.matched_skills,

            screening_results.missing_skills,

            screening_results.status,

            screening_results.screening_date

        FROM candidates

        INNER JOIN screening_results

        ON candidates.candidate_id =
           screening_results.candidate_id

        ORDER BY screening_results.final_score DESC
    """)

    results = cursor.fetchall()

    connection.close()

    return results


# ---------------------------------------
# TEST DATABASE
# ---------------------------------------

if __name__ == "__main__":

    create_tables()

    print(
        "Database created successfully!"
    )
def candidate_already_exists(email, resume_file):
    """
    Check whether a candidate already exists
    using email or resume filename.
    """

    import sqlite3

    conn = sqlite3.connect("resume_screening.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id
        FROM candidates
        WHERE email = ?
           OR resume_file = ?
        LIMIT 1
        """,
        (
            email,
            resume_file
        )
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None