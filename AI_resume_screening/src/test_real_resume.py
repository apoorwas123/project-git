import os

from resume_parser import extract_resume_text

from information_extractor import (
    extract_information
)


# ============================================================
# RESUME PATH
# ============================================================

resume_path = os.path.join(

    "data",

    "resumes",

    "Apoorwa_resume final.pdf"
)


# ============================================================
# CHECK FILE
# ============================================================

print("\nChecking resume path...")

print(
    "Path:",
    os.path.abspath(resume_path)
)


if not os.path.exists(resume_path):

    print("\n❌ Resume file not found!")

    print(
        "\nMake sure this file exists:"
    )

    print(
        os.path.abspath(resume_path)
    )

    exit()


print(
    "\n✅ Resume file found!"
)


# ============================================================
# EXTRACT RESUME TEXT
# ============================================================

print(
    "\nReading resume..."
)


resume_text = extract_resume_text(
    resume_path
)


# ============================================================
# CHECK TEXT EXTRACTION
# ============================================================

if not resume_text:

    print(
        "\n❌ Could not extract resume text."
    )

    exit()


if resume_text.strip() == "File not found.":

    print(
        "\n❌ Resume parser returned "
        "'File not found.'"
    )

    print(
        "\nCheck src/resume_parser.py"
    )

    exit()


print(
    "\n✅ Resume text extracted successfully."
)


# ============================================================
# SHOW EXTRACTED TEXT
# ============================================================

print("\n")

print("=" * 70)

print(
    "EXTRACTED RESUME TEXT"
)

print("=" * 70)

print(
    resume_text[:2000]
)


# ============================================================
# INFORMATION EXTRACTION
# ============================================================

information = extract_information(
    resume_text
)


# ============================================================
# DISPLAY RESULTS
# ============================================================

print("\n")

print("=" * 70)

print(
    "REAL RESUME ANALYSIS"
)

print("=" * 70)


# ============================================================
# NAME
# ============================================================

print("\nName:")

print(
    information["name"]
)


# ============================================================
# EMAIL
# ============================================================

print("\nEmail:")

print(
    information["email"]
)


# ============================================================
# PHONE
# ============================================================

print("\nPhone:")

print(
    information["phone"]
)


# ============================================================
# SKILLS
# ============================================================

print("\nSkills:")

if information["skills"]:

    for skill in information["skills"]:

        print(
            "✓",
            skill
        )

else:

    print(
        "No skills detected."
    )


# ============================================================
# EDUCATION
# ============================================================

print("\nEducation:")

if information["education"]:

    for item in information["education"]:

        print(
            "✓",
            item
        )

else:

    print(
        "No education information detected."
    )


# ============================================================
# EXPERIENCE
# ============================================================

print("\nExperience:")

if information["experience"]:

    for item in information["experience"]:

        print(
            "✓",
            item
        )

else:

    print(
        "No experience information detected."
    )


# ============================================================
# PROJECTS
# ============================================================

print("\nProjects:")

if information["projects"]:

    for item in information["projects"]:

        print(
            "✓",
            item
        )

else:

    print(
        "No projects detected."
    )


# ============================================================
# CERTIFICATIONS
# ============================================================

print("\nCertifications:")

if information["certifications"]:

    for item in information["certifications"]:

        print(
            "✓",
            item
        )

else:

    print(
        "No certifications detected."
    )


# ============================================================
# COMPLETE
# ============================================================

print("\n")

print("=" * 70)

print(
    "✅ RESUME ANALYSIS COMPLETE"
)

print("=" * 70)