import os
import pandas as pd

from resume_parser import extract_resume_text

from information_extractor import (
    extract_information
)

from jd_analyzer import (
    analyze_job_description
)

from matcher import (
    match_resume_with_job
)

from database import (
    create_tables,
    insert_candidate,
    insert_screening_result
)


# ============================================================
# CREATE DATABASE TABLES
# ============================================================

create_tables()


# ============================================================
# PATHS
# ============================================================

RESUME_FOLDER = "../data/resumes"

JOB_DESCRIPTION_PATH = (
    "../data/job_descriptions/data_analyst.txt"
)


# ============================================================
# READ JOB DESCRIPTION
# ============================================================

with open(
    JOB_DESCRIPTION_PATH,
    "r",
    encoding="utf-8"
) as file:

    job_description = file.read()


# ============================================================
# ANALYZE JOB DESCRIPTION
# ============================================================

job_information = (
    analyze_job_description(
        job_description
    )
)

job_skills = (
    job_information["skills"]
)


# ============================================================
# DISPLAY JOB INFORMATION
# ============================================================

print("\n")

print("=" * 80)

print(
    "JOB DESCRIPTION ANALYSIS"
)

print("=" * 80)

print("\nDetected Skills:")

for skill in job_skills:

    print("✓", skill)

print(
    "\nTotal Skills:",
    len(job_skills)
)


# ============================================================
# STORE RESULTS
# ============================================================

results = []


# ============================================================
# PROCESS ALL RESUMES
# ============================================================

for filename in os.listdir(
    RESUME_FOLDER
):

    if not filename.lower().endswith(
        (".pdf", ".docx")
    ):

        continue


    file_path = os.path.join(

        RESUME_FOLDER,

        filename
    )


    print("\n")

    print("-" * 80)

    print(
        "Processing:",
        filename
    )

    print("-" * 80)


    # ========================================================
    # EXTRACT RESUME TEXT
    # ========================================================

    resume_text = (
        extract_resume_text(
            file_path
        )
    )


    if (
        not resume_text
        or
        resume_text == "File not found."
    ):

        print(
            "Could not extract resume text."
        )

        continue


    # ========================================================
    # EXTRACT INFORMATION
    # ========================================================

    resume_information = (
        extract_information(
            resume_text
        )
    )


    resume_skills = (
        resume_information[
            "skills"
        ]
    )


    # ========================================================
    # AI MATCHING
    # ========================================================

    match_result = (
        match_resume_with_job(

            resume_text,

            job_description,

            resume_skills,

            job_skills,

            resume_information[
                "experience"
            ],

            resume_information[
                "education"
            ],

            resume_information[
                "certifications"
            ]
        )
    )


    # ========================================================
    # GET SCORES
    # ========================================================

    skill_score = (
        match_result[
            "skill_score"
        ]
    )

    semantic_score = (
        match_result[
            "semantic_score"
        ]
    )

    experience_score = (
        match_result[
            "experience_score"
        ]
    )

    education_score = (
        match_result[
            "education_score"
        ]
    )

    certification_score = (
        match_result[
            "certification_score"
        ]
    )

    final_score = (
        match_result[
            "final_score"
        ]
    )


    # ========================================================
    # STATUS
    # ========================================================

    if final_score >= 75:

        status = "Shortlisted"

    elif final_score >= 60:

        status = "Review"

    else:

        status = "Not Shortlisted"


    # ========================================================
    # SAVE CANDIDATE
    # ========================================================

    candidate_id = insert_candidate(

        name=resume_information[
            "name"
        ],

        email=resume_information[
            "email"
        ],

        phone=resume_information[
            "phone"
        ],

        resume_file=filename,

        skills=resume_information[
            "skills"
        ],

        education=resume_information[
            "education"
        ],

        experience=resume_information[
            "experience"
        ],

        projects=resume_information[
            "projects"
        ],

        certifications=resume_information[
            "certifications"
        ]
    )


    # ========================================================
    # SAVE SCREENING RESULT
    # ========================================================

    insert_screening_result(

        candidate_id=candidate_id,

        job_title="Data Analyst",

        skill_score=skill_score,

        semantic_score=semantic_score,

        final_score=final_score,

        matched_skills=match_result[
            "matched_skills"
        ],

        missing_skills=match_result[
            "missing_skills"
        ],

        status=status
    )


    # ========================================================
    # STORE RESULT
    # ========================================================

    results.append({

        "Candidate":
            resume_information[
                "name"
            ],

        "Email":
            resume_information[
                "email"
            ],

        "Resume":
            filename,

        "Skill Score":
            skill_score,

        "Semantic Score":
            semantic_score,

        "Experience Score":
            experience_score,

        "Education Score":
            education_score,

        "Certification Score":
            certification_score,

        "Final Score":
            final_score,

        "Matched Skills":
            ", ".join(
                match_result[
                    "matched_skills"
                ]
            ),

        "Missing Skills":
            ", ".join(
                match_result[
                    "missing_skills"
                ]
            ),

        "Status":
            status
    })


# ============================================================
# CHECK RESULTS
# ============================================================

if len(results) == 0:

    print(
        "\nNo valid resumes found."
    )

    exit()


# ============================================================
# CREATE DATAFRAME
# ============================================================

df = pd.DataFrame(
    results
)


# ============================================================
# SORT BY FINAL SCORE
# ============================================================

df = df.sort_values(

    by="Final Score",

    ascending=False
)


# ============================================================
# ADD RANK
# ============================================================

df.insert(

    0,

    "Rank",

    range(
        1,
        len(df) + 1
    )
)


# ============================================================
# DISPLAY RESULTS
# ============================================================

print("\n")

print("=" * 120)

print(
    "AI RESUME SCREENING & CANDIDATE RANKING"
)

print("=" * 120)


print(
    df.to_string(
        index=False
    )
)


# ============================================================
# TOP CANDIDATES
# ============================================================

print("\n")

print("=" * 80)

print(
    "TOP CANDIDATES"
)

print("=" * 80)


for _, row in df.head(5).iterrows():

    print(
        f"\nRank {row['Rank']}: "
        f"{row['Candidate']}"
    )

    print(
        f"Skill Score: "
        f"{row['Skill Score']}%"
    )

    print(
        f"Semantic Score: "
        f"{row['Semantic Score']}%"
    )

    print(
        f"Experience Score: "
        f"{row['Experience Score']}%"
    )

    print(
        f"Education Score: "
        f"{row['Education Score']}%"
    )

    print(
        f"Certification Score: "
        f"{row['Certification Score']}%"
    )

    print(
        f"Final Score: "
        f"{row['Final Score']}%"
    )

    print(
        f"Status: "
        f"{row['Status']}"
    )


# ============================================================
# SAVE CSV
# ============================================================

output_file = (
    "../candidate_ranking.csv"
)


df.to_csv(

    output_file,

    index=False
)


print("\n")

print(
    "Results saved to:"
)

print(
    output_file
)


# ============================================================
# SUMMARY
# ============================================================

total_candidates = len(
    df
)


shortlisted = len(
    df[
        df["Status"]
        == "Shortlisted"
    ]
)


review = len(
    df[
        df["Status"]
        == "Review"
    ]
)


not_shortlisted = len(
    df[
        df["Status"]
        == "Not Shortlisted"
    ]
)


average_score = round(

    df[
        "Final Score"
    ].mean(),

    2
)


print("\n")

print("=" * 80)

print(
    "SCREENING SUMMARY"
)

print("=" * 80)

print(
    "Total Candidates:",
    total_candidates
)

print(
    "Shortlisted:",
    shortlisted
)

print(
    "Review:",
    review
)

print(
    "Not Shortlisted:",
    not_shortlisted
)

print(
    "Average Score:",
    f"{average_score}%"
)

print(
    "\nDatabase updated successfully."
)