# ============================================================
# FIX EVALUATION DATASET
# ============================================================

import os
import pandas as pd


# ============================================================
# PROJECT PATH
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


DATA_FILE = os.path.join(
    BASE_DIR,
    "evaluation",
    "evaluation_data.csv"
)


# ============================================================
# CHECK FILE
# ============================================================

if not os.path.exists(DATA_FILE):

    print()
    print("ERROR: evaluation_data.csv not found.")
    print()
    print(DATA_FILE)

    raise SystemExit(1)


# ============================================================
# LOAD CSV
# ============================================================

df = pd.read_csv(
    DATA_FILE
)


print()
print("=" * 70)
print("CURRENT EVALUATION DATA")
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

    raise SystemExit(1)


# ============================================================
# IMPORTANT PANDAS FIX
# ============================================================

# The column contains only NaN values, so Pandas
# automatically created it as float64.
#
# Convert it to object so text labels such as
# "Review" can be stored.

df["expected_status"] = (
    df["expected_status"]
    .astype("object")
)


# ============================================================
# FIX AI SCORE
# ============================================================

df["ai_score"] = pd.to_numeric(

    df["ai_score"],

    errors="coerce"
)


# ============================================================
# ASSIGN HUMAN LABELS
# ============================================================

for index, row in df.iterrows():

    candidate = str(
        row["candidate"]
    ).strip().lower()


    # --------------------------------------------------------
    # APOORWA RESUME FINAL
    # --------------------------------------------------------

    if "apoorwa_resume final" in candidate:

        df.at[
            index,
            "expected_status"
        ] = "Review"


    # --------------------------------------------------------
    # APOORWA RESUME
    # --------------------------------------------------------

    elif candidate == "apoorwa_resume":

        df.at[
            index,
            "expected_status"
        ] = "Review"


    # --------------------------------------------------------
    # AKARSH RESUME
    # --------------------------------------------------------

    elif "akarsh_resume" in candidate:

        df.at[
            index,
            "expected_status"
        ] = "Not Shortlisted"


# ============================================================
# REMOVE CANDIDATE2
# ============================================================

# candidate2 has no usable resume text in the
# evaluation file, so don't include it in the
# evaluation.

candidate2_mask = (

    df[
        "candidate"
    ]

    .astype(str)

    .str.strip()

    .str.lower()

    .eq("candidate2")
)


df = df[
    ~candidate2_mask
].copy()


# ============================================================
# CLEAN STATUS
# ============================================================

df["expected_status"] = (

    df["expected_status"]

    .fillna("")

    .astype(str)

    .str.strip()
)


# ============================================================
# VALID LABELS
# ============================================================

valid_labels = [

    "Shortlisted",

    "Review",

    "Not Shortlisted"
]


# ============================================================
# CHECK LABELS
# ============================================================

invalid_rows = df[
    ~df[
        "expected_status"
    ].isin(
        valid_labels
    )
]


if len(invalid_rows) > 0:

    print()
    print(
        "WARNING: Some rows have no valid "
        "expected_status:"
    )

    print()

    print(
        invalid_rows[
            [
                "candidate",
                "expected_status"
            ]
        ].to_string(
            index=False
        )
    )


# ============================================================
# KEEP ONLY LABELED RESUMES
# ============================================================

df = df[
    df[
        "expected_status"
    ].isin(
        valid_labels
    )
].copy()


# ============================================================
# ROUND AI SCORES
# ============================================================

df["ai_score"] = (

    pd.to_numeric(

        df["ai_score"],

        errors="coerce"
    )

    .round(2)
)


# ============================================================
# SAVE
# ============================================================

df.to_csv(

    DATA_FILE,

    index=False
)


# ============================================================
# FINAL OUTPUT
# ============================================================

print()
print("=" * 70)
print("EVALUATION DATA FIXED SUCCESSFULLY")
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
    f"Valid evaluation records: {len(df)}"
)

print()

print(
    "File saved:"
)

print(
    DATA_FILE
)

print()

print("=" * 70)
print("NEXT COMMAND")
print("=" * 70)
print()

print(
    "python evaluation\\evaluate_model.py"
)

print()