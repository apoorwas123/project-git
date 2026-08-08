import streamlit as st
import pandas as pd
import os
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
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
# PAGE
# ============================================================

st.set_page_config(
    page_title="Model Evaluation",
    page_icon="📊",
    layout="wide"
)


st.title(
    "📊 AI Resume Screening - Model Evaluation"
)

st.write(
    "Evaluate the performance of the AI resume "
    "screening system using labeled candidate data."
)


# ============================================================
# CHECK DATASET
# ============================================================

if not os.path.exists(DATA_FILE):

    st.error(
        "evaluation_data.csv not found."
    )

    st.info(
        "First run: "
        "`python evaluation\\evaluate_model.py`"
    )

    st.stop()


# ============================================================
# LOAD DATA
# ============================================================

df = pd.read_csv(
    DATA_FILE
)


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

    st.error(
        "Missing columns: "
        +
        ", ".join(
            missing_columns
        )
    )

    st.stop()


# ============================================================
# PREDICTION FUNCTION
# ============================================================

def predict_status(score):

    if score >= 75:

        return "Shortlisted"

    elif score >= 60:

        return "Review"

    else:

        return "Not Shortlisted"


# ============================================================
# PREDICTIONS
# ============================================================

df["predicted_status"] = (

    df["ai_score"]

    .apply(
        predict_status
    )
)


# ============================================================
# LABELS
# ============================================================

labels = [

    "Shortlisted",

    "Review",

    "Not Shortlisted"
]


y_true = (
    df["expected_status"]
    .astype(str)
    .str.strip()
)


y_pred = (
    df["predicted_status"]
    .astype(str)
    .str.strip()
)


# ============================================================
# CALCULATE METRICS
# ============================================================

accuracy = accuracy_score(
    y_true,
    y_pred
)


precision = precision_score(

    y_true,

    y_pred,

    labels=labels,

    average="weighted",

    zero_division=0
)


recall = recall_score(

    y_true,

    y_pred,

    labels=labels,

    average="weighted",

    zero_division=0
)


f1 = f1_score(

    y_true,

    y_pred,

    labels=labels,

    average="weighted",

    zero_division=0
)


# ============================================================
# METRIC CARDS
# ============================================================

st.subheader(
    "📈 Model Performance"
)


col1, col2, col3, col4 = (
    st.columns(4)
)


col1.metric(
    "Accuracy",
    f"{accuracy * 100:.2f}%"
)


col2.metric(
    "Precision",
    f"{precision * 100:.2f}%"
)


col3.metric(
    "Recall",
    f"{recall * 100:.2f}%"
)


col4.metric(
    "F1 Score",
    f"{f1 * 100:.2f}%"
)


# ============================================================
# CONFUSION MATRIX
# ============================================================

st.subheader(
    "🎯 Confusion Matrix"
)


cm = confusion_matrix(

    y_true,

    y_pred,

    labels=labels
)


cm_df = pd.DataFrame(

    cm,

    index=[
        "Actual Shortlisted",
        "Actual Review",
        "Actual Not Shortlisted"
    ],

    columns=[
        "Predicted Shortlisted",
        "Predicted Review",
        "Predicted Not Shortlisted"
    ]
)


st.dataframe(

    cm_df,

    use_container_width=True
)


# ============================================================
# CONFUSION MATRIX HEATMAP
# ============================================================

st.subheader(
    "🔥 Confusion Matrix Visualization"
)


import matplotlib.pyplot as plt


fig, ax = plt.subplots(
    figsize=(8, 6)
)


image = ax.imshow(
    cm
)


ax.set_title(
    "AI Resume Screening Confusion Matrix"
)


ax.set_xlabel(
    "Predicted Status"
)


ax.set_ylabel(
    "Actual Status"
)


ax.set_xticks(
    range(len(labels))
)


ax.set_xticklabels(
    labels,
    rotation=20
)


ax.set_yticks(
    range(len(labels))
)


ax.set_yticklabels(
    labels
)


for i in range(
    len(labels)
):

    for j in range(
        len(labels)
    ):

        ax.text(

            j,

            i,

            cm[i, j],

            ha="center",

            va="center"
        )


plt.tight_layout()


st.pyplot(
    fig
)


# ============================================================
# EVALUATION DATA
# ============================================================

st.subheader(
    "📋 Evaluation Dataset"
)


display_df = df[

    [

        "candidate",

        "expected_status",

        "ai_score",

        "predicted_status"
    ]
]


st.dataframe(

    display_df,

    use_container_width=True,

    hide_index=True
)


# ============================================================
# CORRECT / INCORRECT
# ============================================================

df["prediction_correct"] = (

    df["expected_status"]

    ==
    
    df["predicted_status"]
)


correct = int(
    df["prediction_correct"].sum()
)


incorrect = len(df) - correct


col1, col2 = st.columns(2)


with col1:

    st.success(

        f"✅ Correct Predictions: "
        f"{correct}"
    )


with col2:

    st.error(

        f"❌ Incorrect Predictions: "
        f"{incorrect}"
    )


# ============================================================
# SCORE DISTRIBUTION
# ============================================================

st.subheader(
    "📊 AI Score Distribution"
)


score_distribution = (

    df[
        "ai_score"
    ]

    .value_counts()

    .sort_index()
)


st.bar_chart(
    score_distribution
)


# ============================================================
# DOWNLOAD
# ============================================================

st.subheader(
    "📥 Download Evaluation Results"
)


csv_data = df.to_csv(
    index=False
)


st.download_button(

    label="Download Evaluation Results",

    data=csv_data,

    file_name="model_evaluation.csv",

    mime="text/csv",

    use_container_width=True
)