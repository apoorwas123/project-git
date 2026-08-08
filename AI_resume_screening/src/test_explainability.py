from explainability import generate_explanation


result = generate_explanation(

    final_score=82,

    skill_score=90,

    semantic_score=85,

    experience_score=60,

    education_score=100,

    certification_score=40,

    matched_skills=[
        "Python",
        "SQL",
        "Power BI",
        "Excel"
    ],

    missing_skills=[
        "Tableau",
        "Machine Learning"
    ]
)


print("\n")
print("=" * 60)
print("EXPLAINABLE AI RESULT")
print("=" * 60)


print(
    "\nRecommendation:"
)

print(
    result["recommendation"]
)


print(
    "\nStrengths:"
)

for strength in result["strengths"]:

    print(
        "✓",
        strength
    )


print(
    "\nWeaknesses:"
)

for weakness in result["weaknesses"]:

    print(
        "✗",
        weakness
    )


print(
    "\nMatched Skills:"
)

for skill in result["matched_skills"]:

    print(
        "✓",
        skill
    )


print(
    "\nMissing Skills:"
)

for skill in result["missing_skills"]:

    print(
        "✗",
        skill
    )