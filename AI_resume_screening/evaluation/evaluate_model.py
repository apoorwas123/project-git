# ============================================================
# AI RESUME SCREENING - MODEL EVALUATION
# ============================================================

import os
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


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


OUTPUT_FILE = os.path.join(
    BASE_DIR,
    "evaluation",
    "evaluation_results.csv"
)


# ============================================================
# VALID LABELS
# ============================================================

VALID_LABELS = [

    "Shortlisted",

    "Review",

    "Not Shortlisted"
]


# ============================================================
# NORMALIZE EXPECTED STATUS
# ============================================================

def normalize_status(value):

    if pd.isna(value):

        return None


    value = str(
        value
    ).strip().lower()


    # --------------------------------------------------------
    # SHORTLISTED
    # --------------------------------------------------------

    if value in [

        "shortlisted",

        "shortlist",

        "highly recommended",

        "highly_recommended"
    ]:

        return "Shortlisted"


    # --------------------------------------------------------
    # REVIEW
    # --------------------------------------------------------

    if value in [

        "review",

        "needs review",

        "needs recruiter review"
    ]:

        return "Review"


    # --------------------------------------------------------
    # NOT SHORTLISTED
    # --------------------------------------------------------

    if value in [

        "not shortlisted",

        "not_shortlisted",

        "rejected",

        "reject"
    ]:

        return "Not Shortlisted"


    return None


# ============================================================
# CONVERT AI SCORE TO PREDICTED STATUS
# ============================================================

def predict_status(score):

    try:

        score = float(
            score
        )

    except:

        return None


    # --------------------------------------------------------
    # AI DECISION THRESHOLDS
    # --------------------------------------------------------

    if score >= 75:

        return "Shortlisted"


    elif score >= 60:

        return "Review"


    else:

        return "Not Shortlisted"


# ============================================================
# MAIN EVALUATION FUNCTION
# ============================================================

def evaluate_model():

    print()

    print(
        "=" * 70
    )

    print(
        "AI RESUME SCREENING MODEL EVALUATION"
    )

    print(
        "=" * 70
    )

    print()


    # ========================================================
    # CHECK FILE
    # ========================================================

    if not os.path.exists(
        DATA_FILE
    ):

        print(
            "ERROR: evaluation_data.csv not found."
        )

        print(
            DATA_FILE
        )

        return


    # ========================================================
    # LOAD DATA
    # ========================================================

    df = pd.read_csv(
        DATA_FILE
    )


    print(
        f"Total records found: {len(df)}"
    )


    # ========================================================
    # CHECK COLUMNS
    # ========================================================

    required_columns = [

        "candidate",

        "expected_status",

        "ai_score"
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

        return


    # ========================================================
    # NORMALIZE EXPECTED STATUS
    # ========================================================

    df[
        "expected_status_clean"
    ] = (

        df[
            "expected_status"
        ]

        .apply(
            normalize_status
        )
    )


    # ========================================================
    # CONVERT AI SCORE
    # ========================================================

    df[
        "ai_score"
    ] = pd.to_numeric(

        df[
            "ai_score"
        ],

        errors="coerce"
    )


    # ========================================================
    # GENERATE PREDICTIONS
    # ========================================================

    df[
        "predicted_status"
    ] = (

        df[
            "ai_score"
        ]

        .apply(
            predict_status
        )
    )


    # ========================================================
    # SHOW DATA BEFORE FILTERING
    # ========================================================

    print()

    print(
        "=" * 70
    )

    print(
        "EVALUATION DATA"
    )

    print(
        "=" * 70
    )

    print()


    display_columns = [

        "candidate",

        "expected_status",

        "ai_score",

        "predicted_status"
    ]


    print(

        df[
            display_columns
        ].to_string(
            index=False
        )
    )


    # ========================================================
    # REMOVE INVALID ROWS
    # ========================================================

    valid_mask = (

        df[
            "expected_status_clean"
        ].isin(
            VALID_LABELS
        )

        &

        df[
            "predicted_status"
        ].isin(
            VALID_LABELS
        )

        &

        df[
            "ai_score"
        ].notna()
    )


    evaluation_df = (

        df[
            valid_mask
        ].copy()
    )


    # ========================================================
    # CHECK VALID DATA
    # ========================================================

    print()

    print(
        f"Valid evaluation records: "
        f"{len(evaluation_df)}"
    )


    invalid_count = (

        len(df)

        -

        len(evaluation_df)
    )


    print(
        f"Skipped invalid records: "
        f"{invalid_count}"
    )


    if len(evaluation_df) == 0:

        print()

        print(
            "ERROR: No valid evaluation records."
        )

        print()

        print(
            "Make sure expected_status contains:"
        )

        print(
            "Shortlisted"
        )

        print(
            "Review"
        )

        print(
            "Not Shortlisted"
        )

        return


    # ========================================================
    # ACTUAL AND PREDICTED LABELS
    # ========================================================

    y_true = (

        evaluation_df[
            "expected_status_clean"
        ]

        .astype(str)
    )


    y_pred = (

        evaluation_df[
            "predicted_status"
        ]

        .astype(str)
    )


    # ========================================================
    # METRICS
    # ========================================================

    accuracy = accuracy_score(

        y_true,

        y_pred
    )


    precision = precision_score(

        y_true,

        y_pred,

        labels=VALID_LABELS,

        average="weighted",

        zero_division=0
    )


    recall = recall_score(

        y_true,

        y_pred,

        labels=VALID_LABELS,

        average="weighted",

        zero_division=0
    )


    f1 = f1_score(

        y_true,

        y_pred,

        labels=VALID_LABELS,

        average="weighted",

        zero_division=0
    )


    # ========================================================
    # DISPLAY METRICS
    # ========================================================

    print()

    print(
        "=" * 70
    )

    print(
        "MODEL PERFORMANCE"
    )

    print(
        "=" * 70
    )

    print()


    print(
        f"Accuracy  : {accuracy * 100:.2f}%"
    )


    print(
        f"Precision : {precision * 100:.2f}%"
    )


    print(
        f"Recall    : {recall * 100:.2f}%"
    )


    print(
        f"F1 Score  : {f1 * 100:.2f}%"
    )


    # ========================================================
    # CLASSIFICATION REPORT
    # ========================================================

    print()

    print(
        "=" * 70
    )

    print(
        "CLASSIFICATION REPORT"
    )

    print(
        "=" * 70
    )

    print()


    report = classification_report(

        y_true,

        y_pred,

        labels=VALID_LABELS,

        zero_division=0
    )


    print(
        report
    )


    # ========================================================
    # CONFUSION MATRIX
    # ========================================================

    cm = confusion_matrix(

        y_true,

        y_pred,

        labels=VALID_LABELS
    )


    cm_df = pd.DataFrame(

        cm,

        index=[
            f"Actual: {label}"
            for label in VALID_LABELS
        ],

        columns=[
            f"Predicted: {label}"
            for label in VALID_LABELS
        ]
    )


    print()

    print(
        "=" * 70
    )

    print(
        "CONFUSION MATRIX"
    )

    print(
        "=" * 70
    )

    print()


    print(
        cm_df
    )


    # ========================================================
    # SAVE RESULTS
    # ========================================================

    evaluation_df[
        "expected_status"
    ] = evaluation_df[
        "expected_status_clean"
    ]


    evaluation_df[
        "accuracy"
    ] = accuracy


    evaluation_df[
        "precision"
    ] = precision


    evaluation_df[
        "recall"
    ] = recall


    evaluation_df[
        "f1_score"
    ] = f1


    evaluation_df.to_csv(

        OUTPUT_FILE,

        index=False
    )


    # ========================================================
    # FINAL MESSAGE
    # ========================================================

    print()

    print(
        "=" * 70
    )

    print(
        "EVALUATION COMPLETED"
    )

    print(
        "=" * 70
    )

    print()

    print(
        "Results saved to:"
    )

    print(
        OUTPUT_FILE
    )

    print()


# ============================================================
# RUN
# ============================================================

if __name__ == "__main__":

    evaluate_model()