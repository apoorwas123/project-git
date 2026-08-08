import os
import sys
import pandas as pd


# ============================================================
# PROJECT PATH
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


RESUME_DIR = os.path.join(
    BASE_DIR,
    "data",
    "resumes"
)


OUTPUT_FILE = os.path.join(
    BASE_DIR,
    "evaluation",
    "evaluation_data.csv"
)


# ============================================================
# ADD SRC TO PATH
# ============================================================

if SRC_PATH not in sys.path:

    sys.path.insert(
        0,
        SRC_PATH
    )


# ============================================================
# IMPORT RESUME PARSER
# ============================================================

from resume_parser import (
    extract_resume_text
)


# ============================================================
# FIND RESUMES
# ============================================================

def get_resume_files():

    if not os.path.exists(
        RESUME_DIR
    ):

        print(
            "Resume directory not found:"
        )

        print(
            RESUME_DIR
        )

        return []


    files = []


    for filename in os.listdir(
        RESUME_DIR
    ):

        extension = (

            os.path.splitext(
                filename
            )[1]

            .lower()
        )


        if extension in [
            ".pdf",
            ".docx"
        ]:

            files.append(
                filename
            )


    return sorted(
        files
    )


# ============================================================
# CREATE DATASET
# ============================================================

def create_dataset():

    resume_files = (
        get_resume_files()
    )


    if not resume_files:

        print(
            "No PDF or DOCX resumes found."
        )

        return


    rows = []


    print()

    print(
        "=" * 70
    )

    print(
        "CREATING REAL RESUME EVALUATION DATASET"
    )

    print(
        "=" * 70
    )


    print()


    for index, filename in enumerate(
        resume_files
    ):

        filepath = os.path.join(

            RESUME_DIR,

            filename
        )


        print(
            f"Reading: {filename}"
        )


        try:

            resume_text = (
                extract_resume_text(
                    filepath
                )
            )

        except Exception as error:

            print(
                f"Error: {error}"
            )

            resume_text = ""


        candidate_name = (

            os.path.splitext(
                filename
            )[0]
        )


        rows.append({

            "candidate":
                candidate_name,

            "expected_status":
                "",

            "ai_score":
                0,

            "resume_text":
                resume_text
        })


    df = pd.DataFrame(
        rows
    )


    df.to_csv(

        OUTPUT_FILE,

        index=False
    )


    print()

    print(
        "=" * 70
    )

    print(
        "DATASET CREATED"
    )

    print(
        "=" * 70
    )


    print()

    print(
        f"Total resumes: {len(df)}"
    )


    print()

    print(
        "File:"
    )

    print(
        OUTPUT_FILE
    )


    print()

    print(
        "IMPORTANT:"
    )

    print(
        "Open evaluation_data.csv and fill the"
    )

    print(
        "'expected_status' column using your"
    )

    print(
        "human/recruiter judgment."
    )


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    create_dataset()