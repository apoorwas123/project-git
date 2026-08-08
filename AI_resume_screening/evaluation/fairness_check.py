# ============================================================
# AI RESUME SCREENING
# BIAS & FAIRNESS CHECK
# ============================================================

import re
import os
import pandas as pd


# ============================================================
# SENSITIVE INFORMATION PATTERNS
# ============================================================

SENSITIVE_PATTERNS = {

    "Gender": [
        r"\bmale\b",
        r"\bfemale\b",
        r"\bman\b",
        r"\bwoman\b",
        r"\bnon[- ]?binary\b"
    ],

    "Age": [
        r"\bage\s*[:\-]?\s*\d+",
        r"\b\d{1,2}\s*years?\s*old\b",
        r"\bdate of birth\b",
        r"\bdob\b"
    ],

    "Religion": [
        r"\bhindu\b",
        r"\bmuslim\b",
        r"\bchristian\b",
        r"\bsikh\b",
        r"\bbuddhist\b",
        r"\bjain\b"
    ],

    "Caste": [
        r"\bcaste\b",
        r"\bsc\b",
        r"\bst\b",
        r"\bobc\b",
        r"\bgeneral category\b"
    ],

    "Marital Status": [
        r"\bmarried\b",
        r"\bunmarried\b",
        r"\bsingle\b",
        r"\bmarital status\b"
    ],

    "Photo": [
        r"\bphotograph\b",
        r"\bphoto\b",
        r"\bpassport size\b"
    ]
}


# ============================================================
# CHECK SENSITIVE INFORMATION
# ============================================================

def detect_sensitive_information(text):

    if not text:

        return {}


    text = text.lower()


    detected = {}


    for category, patterns in (
        SENSITIVE_PATTERNS.items()
    ):

        matches = []


        for pattern in patterns:

            found = re.findall(
                pattern,
                text
            )


            if found:

                matches.extend(
                    found
                )


        if matches:

            detected[category] = list(
                set(matches)
            )


    return detected


# ============================================================
# FAIRNESS SCORE
# ============================================================

def calculate_fairness_score(
    detected_information
):

    if not detected_information:

        return 100


    penalty = 0


    for category in detected_information:

        if category == "Gender":

            penalty += 15

        elif category == "Age":

            penalty += 15

        elif category == "Religion":

            penalty += 15

        elif category == "Caste":

            penalty += 15

        elif category == "Marital Status":

            penalty += 10

        elif category == "Photo":

            penalty += 10


    score = max(
        0,
        100 - penalty
    )


    return score


# ============================================================
# FAIRNESS LEVEL
# ============================================================

def get_fairness_level(score):

    if score >= 90:

        return "Low Bias Risk"

    elif score >= 70:

        return "Moderate Bias Risk"

    else:

        return "High Bias Risk"


# ============================================================
# CHECK RESUME
# ============================================================

def check_resume_fairness(
    resume_text,
    candidate_name="Candidate"
):

    detected = (
        detect_sensitive_information(
            resume_text
        )
    )


    fairness_score = (
        calculate_fairness_score(
            detected
        )
    )


    fairness_level = (
        get_fairness_level(
            fairness_score
        )
    )


    return {

        "candidate":
            candidate_name,

        "detected_information":
            detected,

        "fairness_score":
            fairness_score,

        "fairness_level":
            fairness_level
    }


# ============================================================
# EVALUATE CSV DATA
# ============================================================

def evaluate_fairness_dataset(
    csv_file
):

    if not os.path.exists(
        csv_file
    ):

        print(
            "Evaluation file not found."
        )

        return


    df = pd.read_csv(
        csv_file
    )


    if "resume_text" not in df.columns:

        print(
            "ERROR: CSV must contain "
            "'resume_text' column."
        )

        return


    results = []


    for index, row in df.iterrows():

        candidate_name = row.get(

            "candidate",

            f"Candidate_{index + 1}"
        )


        result = check_resume_fairness(

            row["resume_text"],

            candidate_name
        )


        results.append({

            "Candidate":
                candidate_name,

            "Fairness Score":
                result[
                    "fairness_score"
                ],

            "Fairness Level":
                result[
                    "fairness_level"
                ],

            "Sensitive Information":
                ", ".join(
                    result[
                        "detected_information"
                    ].keys()
                )
        })


    result_df = pd.DataFrame(
        results
    )


    print()
    print("=" * 70)
    print(
        "AI RESUME SCREENING FAIRNESS EVALUATION"
    )
    print("=" * 70)


    print()

    print(
        result_df.to_string(
            index=False
        )
    )


    output_file = os.path.join(

        os.path.dirname(
            csv_file
        ),

        "fairness_results.csv"
    )


    result_df.to_csv(

        output_file,

        index=False
    )


    print()

    print(
        "Fairness results saved to:"
    )

    print(
        output_file
    )


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":

    print()
    print("=" * 70)
    print(
        "FAIRNESS CHECK DEMO"
    )
    print("=" * 70)


    sample_resume = """

    John Doe

    Data Analyst

    Python, SQL, Power BI, Excel

    B.Tech in Computer Science

    2 years of experience in data analytics.

    Male

    """

    result = check_resume_fairness(

        sample_resume,

        "John Doe"
    )


    print()

    print(
        "Candidate:",
        result["candidate"]
    )

    print()

    print(
        "Fairness Score:",
        result["fairness_score"]
    )

    print()

    print(
        "Fairness Level:",
        result["fairness_level"]
    )

    print()

    print(
        "Detected Information:"
    )

    if result[
        "detected_information"
    ]:

        for category, values in (
            result[
                "detected_information"
            ].items()
        ):

            print(
                f"  {category}: "
                f"{values}"
            )

    else:

        print(
            "  None"
        )


    print()
    print("=" * 70)