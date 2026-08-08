# ============================================================
# EXPLAINABLE AI MODULE
# ============================================================


def generate_recommendation(final_score):

    if final_score >= 85:

        return "Highly Recommended"

    elif final_score >= 75:

        return "Recommended"

    elif final_score >= 60:

        return "Needs Recruiter Review"

    else:

        return "Not Recommended"


# ============================================================
# FIND STRONGEST FACTORS
# ============================================================

def find_strengths(

    skill_score,

    semantic_score,

    experience_score,

    education_score,

    certification_score
):

    scores = {

        "Skills": skill_score,

        "Semantic Similarity":
            semantic_score,

        "Experience":
            experience_score,

        "Education":
            education_score,

        "Certifications":
            certification_score
    }


    sorted_scores = sorted(

        scores.items(),

        key=lambda x: x[1],

        reverse=True
    )


    strengths = []


    for factor, score in sorted_scores:

        if score >= 70:

            strengths.append(

                f"{factor} ({score:.1f}%)"
            )


    return strengths


# ============================================================
# FIND WEAKNESSES
# ============================================================

def find_weaknesses(

    skill_score,

    semantic_score,

    experience_score,

    education_score,

    certification_score
):

    scores = {

        "Skills": skill_score,

        "Semantic Similarity":
            semantic_score,

        "Experience":
            experience_score,

        "Education":
            education_score,

        "Certifications":
            certification_score
    }


    sorted_scores = sorted(

        scores.items(),

        key=lambda x: x[1]
    )


    weaknesses = []


    for factor, score in sorted_scores:

        if score < 60:

            weaknesses.append(

                f"{factor} ({score:.1f}%)"
            )


    return weaknesses


# ============================================================
# GENERATE EXPLANATION
# ============================================================

def generate_explanation(

    final_score,

    skill_score,

    semantic_score,

    experience_score,

    education_score,

    certification_score,

    matched_skills,

    missing_skills
):

    recommendation = (
        generate_recommendation(
            final_score
        )
    )


    strengths = find_strengths(

        skill_score,

        semantic_score,

        experience_score,

        education_score,

        certification_score
    )


    weaknesses = find_weaknesses(

        skill_score,

        semantic_score,

        experience_score,

        education_score,

        certification_score
    )


    explanation = {

        "recommendation":
            recommendation,

        "strengths":
            strengths,

        "weaknesses":
            weaknesses,

        "matched_skills":
            matched_skills,

        "missing_skills":
            missing_skills
    }


    return explanation