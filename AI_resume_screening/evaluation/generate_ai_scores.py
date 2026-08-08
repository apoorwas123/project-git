# ============================================================
# GENERATE REAL AI SCORES FOR EVALUATION DATASET
# ============================================================

import os
import sys
import pandas as pd


# ============================================================
# PROJECT PATHS
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

SRC_PATH = os.path.join(
    BASE_DIR,
    "src"
)

DATA_FILE = os.path.join(
    BASE_DIR,
    "evaluation",
    "evaluation_data.csv"
)


# ============================================================
# ADD SRC TO PYTHON PATH
# ============================================================

if SRC_PATH not in sys.path:

    sys.path.insert(
        0,
        SRC_PATH
    )


# ============================================================
# IMPORT PROJECT MODULES
# ============================================================

from information_extractor import (
    extract_information
)

from jd_analyzer import (
    analyze_job_description
)

from matcher import (
    match_resume_with_job
)


# ============================================================
# JOB DESCRIPTION
# ============================================================

JOB_DESCRIPTION = """

We are looking for a Data Analyst who can analyze
business data and create meaningful insights.

Required skills:

Python, SQL, Excel and Power BI.

The candidate should have experience in:

data cleaning,
exploratory data analysis,
data visualization,
dashboard development.

Knowledge of Tableau and statistics is an advantage.

Candidates should have strong analytical and
problem-solving abilities.

"""


# ============================================================
# CHECK DATA FILE
# ============================================================

if not os.path.exists(DATA_FILE):

    print()
    print("ERROR: evaluation_data.csv not found.")
    print(DATA_FILE)

    sys.exit(1)


# ============================================================
# LOAD DATA
# ============================================================

df = pd.read_csv(
    DATA_FILE
)


# ============================================================
# CHECK REQUIRED COLUMNS
# ============================================================

required_columns = [

    "candidate",
    "expected_status",
    "ai_score",
    "resume_text"
]


missing_columns = [

    column

    for column in required_columns

    if column not in df.columns
]


if missing_columns:

    print()
    print(
        "ERROR: Missing columns:"
    )

    print(
        missing_columns
    )

    sys.exit(1)


# ============================================================
# FIX AI SCORE DATA TYPE
# ============================================================

# This is the important fix.
# Convert ai_score to float so decimal AI scores
# can be stored correctly.

df["ai_score"] = pd.to_numeric(

    df["ai_score"],

    errors="coerce"
).astype(float)


# ============================================================
# ANALYZE JOB DESCRIPTION
# ============================================================

print()
print("=" * 70)
print("ANALYZING JOB DESCRIPTION")
print("=" * 70)


job_information = analyze_job_description(

    JOB_DESCRIPTION
)


job_skills = job_information.get(
    "skills",
    []
)


core_skills = job_information.get(
    "core_skills",
    []
)


secondary_skills = job_information.get(
    "secondary_skills",
    []
)


# ============================================================
# DISPLAY JOB SKILLS
# ============================================================

print()

print(
    "Detected Job Skills:"
)

print(
    job_skills
)

print()

print(
    "Core Skills:"
)

print(
    core_skills
)

print()

print(
    "Secondary Skills:"
)

print(
    secondary_skills
)


# ============================================================
# PROCESS EACH RESUME
# ============================================================

print()
print("=" * 70)
print("GENERATING REAL AI SCORES")
print("=" * 70)


for index, row in df.iterrows():

    candidate = row[
        "candidate"
    ]


    resume_text = str(
        row[
            "resume_text"
        ]
    )


    print()

    print(
        f"[{index + 1}/{len(df)}] "
        f"Processing: {candidate}"
    )


    # --------------------------------------------------------
    # CHECK RESUME TEXT
    # --------------------------------------------------------

    if (

        not resume_text.strip()

        or

        resume_text.strip().lower()
        == "nan"

    ):

        print(
            "  ❌ Resume text is empty."
        )

        continue


    # --------------------------------------------------------
    # INFORMATION EXTRACTION
    # --------------------------------------------------------

    try:

        information = (
            extract_information(
                resume_text
            )
        )

    except Exception as error:

        print(
            "  ❌ Information extraction failed:"
        )

        print(
            f"  {error}"
        )

        continue


    # --------------------------------------------------------
    # GET RESUME INFORMATION
    # --------------------------------------------------------

    resume_skills = information.get(
        "skills",
        []
    )


    experience = information.get(
        "experience",
        []
    )


    education = information.get(
        "education",
        []
    )


    certifications = information.get(
        "certifications",
        []
    )


    projects = information.get(
        "projects",
        []
    )


    # --------------------------------------------------------
    # MATCH RESUME WITH JOB
    # --------------------------------------------------------

    try:

        result = match_resume_with_job(

            resume_text,

            JOB_DESCRIPTION,

            resume_skills,

            core_skills,

            secondary_skills,

            experience,

            education,

            certifications,

            projects
        )

    except Exception as error:

        print(
            "  ❌ Matching failed:"
        )

        print(
            f"  {error}"
        )

        continue


    # --------------------------------------------------------
    # GET AI SCORES
    # --------------------------------------------------------

    ai_score = float(
        result.get(
            "final_score",
            0
        )
    )


    semantic_score = float(
        result.get(
            "semantic_score",
            0
        )
    )


    skill_score = float(
        result.get(
            "skill_score",
            0
        )
    )


    # --------------------------------------------------------
    # SAVE SCORE
    # --------------------------------------------------------

    df.loc[
        index,
        "ai_score"
    ] = ai_score


    print(
        f"  ✅ AI Score: "
        f"{ai_score:.2f}%"
    )


    print(
        f"  Semantic Score: "
        f"{semantic_score:.2f}%"
    )


    print(
        f"  Skill Score: "
        f"{skill_score:.2f}%"
    )


# ============================================================
# ROUND AI SCORES
# ============================================================

df["ai_score"] = df[
    "ai_score"
].round(2)


# ============================================================
# SAVE DATASET
# ============================================================

df.to_csv(

    DATA_FILE,

    index=False
)


# ============================================================
# DISPLAY FINAL RESULTS
# ============================================================

print()
print("=" * 70)
print("AI SCORE GENERATION COMPLETED")
print("=" * 70)

print()

print(
    df[
        [
            "candidate",
            "expected_status",
            "ai_score"
        ]
    ].to_string(
        index=False
    )
)


print()

print(
    "Updated file:"
)

print(
    DATA_FILE
)


print()

print(
    "Next command:"
)

print(
    "python evaluation\\evaluate_model.py"
)

print()