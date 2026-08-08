from resume_parser import extract_resume_text
from information_extractor import extract_information
from jd_analyzer import analyze_job_description
from matcher import match_resume_with_job


# ---------------------------------
# FILE PATHS
# ---------------------------------

resume_path = "../data/resumes/Apoorwa_resume final.pdf"

job_path = "../data/job_descriptions/data_analyst.txt"


# ---------------------------------
# READ RESUME
# ---------------------------------

resume_text = extract_resume_text(
    resume_path
)


# ---------------------------------
# EXTRACT RESUME INFORMATION
# ---------------------------------

resume_information = extract_information(
    resume_text
)


resume_skills = resume_information[
    "skills"
]


# ---------------------------------
# READ JOB DESCRIPTION
# ---------------------------------

with open(
    job_path,
    "r",
    encoding="utf-8"
) as file:

    job_description = file.read()


# ---------------------------------
# ANALYZE JOB DESCRIPTION
# ---------------------------------

job_information = analyze_job_description(
    job_description
)

job_skills = job_information[
    "skills"
]


# ---------------------------------
# MATCH
# ---------------------------------

result = match_resume_with_job(

    resume_text,

    job_description,

    resume_skills,

    job_skills
)


# ---------------------------------
# DISPLAY RESULT
# ---------------------------------

print("\n")
print("=" * 60)
print("AI RESUME SCREENING RESULT")
print("=" * 60)

print("\nSkill Match Score:")
print(
    result["skill_score"],
    "%"
)

print("\nSemantic Similarity:")
print(
    result["semantic_score"],
    "%"
)

print("\nFinal Match Score:")
print(
    result["final_score"],
    "%"
)

print("\nMatched Skills:")

for skill in result[
    "matched_skills"
]:

    print("✓", skill)


print("\nMissing Skills:")

for skill in result[
    "missing_skills"
]:

    print("✗", skill)