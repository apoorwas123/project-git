from smart_ranker import (
    calculate_core_skill_score,
    calculate_smart_score
)


resume_skills = [

    "Python",

    "SQL",

    "Power BI",

    "Excel",

    "Pandas"
]


core_skills = [

    "Python",

    "SQL",

    "Power BI"
]


secondary_skills = [

    "Excel",

    "Pandas",

    "Tableau"
]


result = calculate_core_skill_score(

    resume_skills,

    core_skills,

    secondary_skills
)


print("\n")
print("=" * 60)
print("SMART SKILL ANALYSIS")
print("=" * 60)


print(
    "\nCore Skill Score:",
    result["core_score"]
)


print(
    "Secondary Skill Score:",
    result["secondary_score"]
)


print(
    "Combined Skill Score:",
    result["skill_score"]
)


print(
    "\nMatched Core Skills:"
)


for skill in result["matched_core"]:

    print(
        "✓",
        skill
    )


print(
    "\nMissing Core Skills:"
)


for skill in result["missing_core"]:

    print(
        "✗",
        skill
    )


final_score = calculate_smart_score(

    skill_score=result["skill_score"],

    semantic_score=85,

    experience_score=75,

    education_score=100,

    certification_score=60,

    project_score=80
)


print(
    "\nFinal Smart Score:",
    final_score
)