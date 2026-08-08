# ============================================================
# SMART AI RANKING MODULE
# ============================================================


def normalize_skills(skills):

    return {
        skill.lower().strip()
        for skill in skills
        if skill
    }


# ============================================================
# CORE SKILL MATCH
# ============================================================

def calculate_core_skill_score(
    resume_skills,
    core_skills,
    secondary_skills
):

    resume = normalize_skills(
        resume_skills
    )

    core = normalize_skills(
        core_skills
    )

    secondary = normalize_skills(
        secondary_skills
    )

    matched_core = [
        skill
        for skill in core
        if skill in resume
    ]

    missing_core = [
        skill
        for skill in core
        if skill not in resume
    ]

    matched_secondary = [
        skill
        for skill in secondary
        if skill in resume
    ]

    missing_secondary = [
        skill
        for skill in secondary
        if skill not in resume
    ]


    # --------------------------------------------------------
    # CORE SCORE
    # --------------------------------------------------------

    if len(core) > 0:

        core_score = (
            len(matched_core)
            /
            len(core)
        ) * 100

    else:

        core_score = 0


    # --------------------------------------------------------
    # SECONDARY SCORE
    # --------------------------------------------------------

    if len(secondary) > 0:

        secondary_score = (
            len(matched_secondary)
            /
            len(secondary)
        ) * 100

    else:

        secondary_score = 0


    # --------------------------------------------------------
    # COMBINED SKILL SCORE
    # --------------------------------------------------------

    if len(core) > 0 and len(secondary) > 0:

        combined_score = (

            core_score * 0.70

            +

            secondary_score * 0.30
        )

    elif len(core) > 0:

        combined_score = core_score

    elif len(secondary) > 0:

        combined_score = secondary_score

    else:

        combined_score = 0


    return {

        "skill_score":
            round(
                combined_score,
                2
            ),

        "core_score":
            round(
                core_score,
                2
            ),

        "secondary_score":
            round(
                secondary_score,
                2
            ),

        "matched_core":
            matched_core,

        "missing_core":
            missing_core,

        "matched_secondary":
            matched_secondary,

        "missing_secondary":
            missing_secondary
    }


# ============================================================
# EXPERIENCE SCORE
# ============================================================

def calculate_experience_score(
    experience
):

    if not experience:

        return 0


    text = " ".join(
        experience
    ).lower()


    score = 0


    # Internship
    if "intern" in text:

        score += 40


    # Work experience
    if (
        "experience" in text
        or
        "worked" in text
        or
        "employment" in text
    ):

        score += 30


    # Relevant job roles
    if (
        "analyst" in text
        or
        "developer" in text
        or
        "engineer" in text
        or
        "scientist" in text
    ):

        score += 30


    return min(
        score,
        100
    )


# ============================================================
# PROJECT SCORE
# ============================================================

def calculate_project_score(
    projects
):

    if not projects:

        return 0


    number_of_projects = len(
        projects
    )


    if number_of_projects >= 3:

        return 100

    elif number_of_projects == 2:

        return 80

    elif number_of_projects == 1:

        return 60

    return 0


# ============================================================
# FINAL SMART SCORE
# ============================================================

def calculate_smart_score(

    skill_score,

    semantic_score,

    experience_score,

    education_score,

    certification_score,

    project_score
):

    final_score = (

        skill_score * 0.35

        +

        semantic_score * 0.25

        +

        experience_score * 0.20

        +

        education_score * 0.10

        +

        certification_score * 0.05

        +

        project_score * 0.05
    )


    return round(
        final_score,
        2
    )