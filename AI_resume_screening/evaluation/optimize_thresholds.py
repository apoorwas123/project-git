# ============================================================
# AI RESUME SCREENING
# THRESHOLD OPTIMIZATION
# ============================================================

import os
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


# ============================================================
# PATH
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
# VALID LABELS
# ============================================================

LABELS = [

    "Shortlisted",

    "Review",

    "Not Shortlisted"
]


# ============================================================
# NORMALIZE STATUS
# ============================================================

def normalize_status(value):

    if pd.isna(value):

        return None


    value = str(
        value
    ).strip().lower()


    if value in [

        "shortlisted",

        "shortlist",

        "highly recommended"
    ]:

        return "Shortlisted"


    if value in [

        "review",

        "needs review",

        "needs recruiter review"
    ]:

        return "Review"


    if value in [

        "not shortlisted",

        "not_shortlisted",

        "rejected"
    ]:

        return "Not Shortlisted"


    return None


# ============================================================
# PREDICT STATUS
# ============================================================

def predict_status(

    score,

    shortlist_threshold,

    review_threshold

):

    if score >= shortlist_threshold:

        return "Shortlisted"


    elif score >= review_threshold:

        return "Review"


    else:

        return "Not Shortlisted"


# ============================================================
# LOAD DATA
# ============================================================

if not os.path.exists(
    DATA_FILE
):

    print(
        "evaluation_data.csv not found."
    )

    raise SystemExit


df = pd.read_csv(
    DATA_FILE
)


# ============================================================
# CHECK COLUMNS
# ============================================================

required_columns = [

    "candidate",

    "expected_status",

    "ai_score"
]


for column in required_columns:

    if column not in df.columns:

        print(
            f"Missing column: {column}"
        )

        raise SystemExit


# ============================================================
# CLEAN DATA
# ============================================================

df[
    "expected_status"
] = (

    df[
        "expected_status"
    ]

    .apply(
        normalize_status
    )
)


df[
    "ai_score"
] = pd.to_numeric(

    df[
        "ai_score"
    ],

    errors="coerce"
)


df = df.dropna(

    subset=[

        "expected_status",

        "ai_score"
    ]
)


df = df[
    df[
        "expected_status"
    ].isin(LABELS)
]


# ============================================================
# CHECK DATA SIZE
# ============================================================

print()

print(
    "=" * 70
)

print(
    "THRESHOLD OPTIMIZATION"
)

print(
    "=" * 70
)

print()

print(
    f"Evaluation records: {len(df)}"
)

print()


if len(df) < 3:

    print(
        "WARNING: You have fewer than 3 "
        "labeled resumes."
    )

    print()

    print(
        "Threshold optimization will not "
        "be statistically meaningful."
    )

    print()


# ============================================================
# GRID SEARCH
# ============================================================

results = []


for shortlist_threshold in range(

    60,

    91,

    5

):

    for review_threshold in range(

        40,

        shortlist_threshold,

        5

    ):

        predictions = [

            predict_status(

                score,

                shortlist_threshold,

                review_threshold
            )

            for score in df[
                "ai_score"
            ]
        ]


        y_true = df[
            "expected_status"
        ]


        y_pred = predictions


        accuracy = accuracy_score(

            y_true,

            y_pred
        )


        precision = precision_score(

            y_true,

            y_pred,

            labels=LABELS,

            average="weighted",

            zero_division=0
        )


        recall = recall_score(

            y_true,

            y_pred,

            labels=LABELS,

            average="weighted",

            zero_division=0
        )


        f1 = f1_score(

            y_true,

            y_pred,

            labels=LABELS,

            average="weighted",

            zero_division=0
        )


        results.append({

            "shortlist_threshold":
                shortlist_threshold,

            "review_threshold":
                review_threshold,

            "accuracy":
                accuracy,

            "precision":
                precision,

            "recall":
                recall,

            "f1_score":
                f1
        })


# ============================================================
# RESULTS DATAFRAME
# ============================================================

results_df = pd.DataFrame(
    results
)


# ============================================================
# SORT BY F1
# ============================================================

results_df = results_df.sort_values(

    [

        "f1_score",

        "accuracy"
    ],

    ascending=False
)


# ============================================================
# BEST THRESHOLD
# ============================================================

best = results_df.iloc[0]


best_shortlist = int(

    best[
        "shortlist_threshold"
    ]
)


best_review = int(

    best[
        "review_threshold"
    ]
)


# ============================================================
# DISPLAY BEST RESULT
# ============================================================

print(
    "=" * 70
)

print(
    "BEST THRESHOLDS"
)

print(
    "=" * 70
)

print()


print(
    f"Shortlisted threshold: "
    f"{best_shortlist}"
)


print(
    f"Review threshold: "
    f"{best_review}"
)


print()


print(
    f"Accuracy : "
    f"{best['accuracy'] * 100:.2f}%"
)


print(
    f"Precision: "
    f"{best['precision'] * 100:.2f}%"
)


print(
    f"Recall   : "
    f"{best['recall'] * 100:.2f}%"
)


print(
    f"F1 Score : "
    f"{best['f1_score'] * 100:.2f}%"
)


# ============================================================
# TOP 10
# ============================================================

print()

print(
    "=" * 70
)

print(
    "TOP 10 THRESHOLD COMBINATIONS"
)

print(
    "=" * 70
)

print()


print(

    results_df.head(10).to_string(
        index=False
    )
)


# ============================================================
# SAVE RESULTS
# ============================================================

output_file = os.path.join(

    BASE_DIR,

    "evaluation",

    "threshold_results.csv"
)


results_df.to_csv(

    output_file,

    index=False
)


# ============================================================
# SAVE BEST THRESHOLDS
# ============================================================

best_file = os.path.join(

    BASE_DIR,

    "evaluation",

    "best_thresholds.txt"
)


with open(

    best_file,

    "w",

    encoding="utf-8"

) as file:

    file.write(

        f"Shortlisted threshold: "
        f"{best_shortlist}\n"
    )

    file.write(

        f"Review threshold: "
        f"{best_review}\n"
    )

    file.write(

        f"Accuracy: "
        f"{best['accuracy'] * 100:.2f}%\n"
    )

    file.write(

        f"Precision: "
        f"{best['precision'] * 100:.2f}%\n"
    )

    file.write(

        f"Recall: "
        f"{best['recall'] * 100:.2f}%\n"
    )

    file.write(

        f"F1 Score: "
        f"{best['f1_score'] * 100:.2f}%\n"
    )


# ============================================================
# COMPLETE
# ============================================================

print()

print(
    "=" * 70
)

print(
    "OPTIMIZATION COMPLETED"
)

print(
    "=" * 70
)

print()

print(
    "Results saved to:"
)

print(
    output_file
)

print()

print(
    "Best thresholds saved to:"
)

print(
    best_file
)

print()