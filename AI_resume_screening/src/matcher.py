# ============================================================
# AI RESUME SCREENING - SMART MATCHER
# ============================================================

from semantic_matcher import (
    calculate_semantic_similarity
)


# ============================================================
# HELPER FUNCTION
# ============================================================

def normalize_list(value):

    if value is None:

        return []


    if isinstance(value, str):

        return [

            item.strip()

            for item in value.split(",")

            if item.strip()
        ]


    if isinstance(value, list):

        return [

            str(item).strip()

            for item in value

            if str(item).strip()
        ]


    return []


# ============================================================
# NORMALIZE SKILLS
# ============================================================

def normalize_skill(skill):

    return (

        str(skill)

        .lower()

        .strip()
    )


# ============================================================
# MATCH SKILLS
# ============================================================

def find_skill_matches(

    resume_skills,

    required_skills

):

    resume_skills = normalize_list(
        resume_skills
    )


    required_skills = normalize_list(
        required_skills
    )


    resume_normalized = [

        normalize_skill(skill)

        for skill in resume_skills
    ]


    matched = []

    missing = []


    for required in required_skills:

        required_normalized = (
            normalize_skill(
                required
            )
        )


        found = False


        # ----------------------------------------------------
        # EXACT / PARTIAL MATCH
        # ----------------------------------------------------

        for resume_skill in resume_normalized:

            if (

                required_normalized
                in
                resume_skill

            ) or (

                resume_skill
                in
                required_normalized

            ):

                found = True

                break


        if found:

            matched.append(
                required
            )

        else:

            missing.append(
                required
            )


    return matched, missing


# ============================================================
# CALCULATE SKILL SCORE
# ============================================================

def calculate_skill_score(

    matched_skills,

    required_skills

):

    required_skills = normalize_list(

        required_skills
    )


    if not required_skills:

        return 0.0


    matched_skills = normalize_list(

        matched_skills
    )


    score = (

        len(matched_skills)

        /

        len(required_skills)

    ) * 100


    return round(

        min(
            score,
            100
        ),

        2
    )


# ============================================================
# CORE SKILL SCORE
# ============================================================

def calculate_core_score(

    matched_core,

    core_skills

):

    core_skills = normalize_list(

        core_skills
    )


    if not core_skills:

        return 100.0


    matched_core = normalize_list(

        matched_core
    )


    score = (

        len(matched_core)

        /

        len(core_skills)

    ) * 100


    return round(

        min(
            score,
            100
        ),

        2
    )


# ============================================================
# SECONDARY SKILL SCORE
# ============================================================

def calculate_secondary_score(

    matched_secondary,

    secondary_skills

):

    secondary_skills = normalize_list(

        secondary_skills
    )


    if not secondary_skills:

        return 100.0


    matched_secondary = normalize_list(

        matched_secondary
    )


    score = (

        len(matched_secondary)

        /

        len(secondary_skills)

    ) * 100


    return round(

        min(
            score,
            100
        ),

        2
    )


# ============================================================
# EXPERIENCE SCORE
# ============================================================

def calculate_experience_score(

    experience

):

    if not experience:

        return 0.0


    experience_text = str(
        experience
    ).lower()


    # --------------------------------------------------------
    # SEARCH FOR YEARS
    # --------------------------------------------------------

    import re


    matches = re.findall(

        r"(\d+(?:\.\d+)?)\s*\+?\s*years?",

        experience_text
    )


    if not matches:

        return 50.0


    years = max(

        float(value)

        for value in matches
    )


    # --------------------------------------------------------
    # SCORE
    # --------------------------------------------------------

    if years >= 5:

        return 100.0

    elif years >= 3:

        return 90.0

    elif years >= 2:

        return 80.0

    elif years >= 1:

        return 70.0

    else:

        return 50.0


# ============================================================
# EDUCATION SCORE
# ============================================================

def calculate_education_score(

    education

):

    if not education:

        return 0.0


    education_text = str(

        education

    ).lower()


    score = 50.0


    if (

        "b.tech" in education_text

        or

        "btech" in education_text

        or

        "b.e" in education_text

        or

        "bachelor" in education_text

    ):

        score = 80.0


    if (

        "m.tech" in education_text

        or

        "mtech" in education_text

        or

        "master" in education_text

        or

        "mba" in education_text

        or

        "m.sc" in education_text

    ):

        score = 100.0


    return score


# ============================================================
# CERTIFICATION SCORE
# ============================================================

def calculate_certification_score(

    certifications

):

    if not certifications:

        return 0.0


    if isinstance(

        certifications,

        list

    ):

        count = len(
            certifications
        )

    else:

        count = 1


    if count >= 3:

        return 100.0

    elif count == 2:

        return 85.0

    else:

        return 70.0


# ============================================================
# PROJECT SCORE
# ============================================================

def calculate_project_score(

    projects

):

    if not projects:

        return 0.0


    if isinstance(

        projects,

        list

    ):

        count = len(
            projects
        )

    else:

        count = 1


    if count >= 3:

        return 100.0

    elif count == 2:

        return 85.0

    else:

        return 70.0


# ============================================================
# FINAL SCORE
# ============================================================

def calculate_final_score(

    core_score,

    secondary_score,

    semantic_score,

    experience_score,

    education_score,

    certification_score,

    project_score

):

    # --------------------------------------------------------
    # WEIGHTS
    # --------------------------------------------------------

    core_weight = 0.245

    secondary_weight = 0.105

    semantic_weight = 0.25

    experience_weight = 0.20

    education_weight = 0.10

    certification_weight = 0.05

    project_weight = 0.05


    # --------------------------------------------------------
    # WEIGHTED SCORE
    # --------------------------------------------------------

    final_score = (

        core_score
        * core_weight

        +

        secondary_score
        * secondary_weight

        +

        semantic_score
        * semantic_weight

        +

        experience_score
        * experience_weight

        +

        education_score
        * education_weight

        +

        certification_score
        * certification_weight

        +

        project_score
        * project_weight
    )


    return round(

        min(
            max(
                final_score,
                0
            ),

            100
        ),

        2
    )


# ============================================================
# MAIN MATCHING FUNCTION
# ============================================================

def match_resume_with_job(

    resume_text,

    job_description,

    resume_skills,

    core_skills=None,

    secondary_skills=None,

    experience=None,

    education=None,

    certifications=None,

    projects=None

):

    # ========================================================
    # NORMALIZE INPUTS
    # ========================================================

    resume_skills = normalize_list(

        resume_skills
    )


    core_skills = normalize_list(

        core_skills
    )


    secondary_skills = normalize_list(

        secondary_skills
    )


    experience = normalize_list(

        experience
    )


    education = normalize_list(

        education
    )


    certifications = normalize_list(

        certifications
    )


    projects = normalize_list(

        projects
    )


    # ========================================================
    # ALL REQUIRED SKILLS
    # ========================================================

    required_skills = (

        core_skills

        +

        secondary_skills
    )


    # ========================================================
    # SKILL MATCHING
    # ========================================================

    matched_skills, missing_skills = (

        find_skill_matches(

            resume_skills,

            required_skills
        )
    )


    matched_core, missing_core = (

        find_skill_matches(

            resume_skills,

            core_skills
        )
    )


    matched_secondary, missing_secondary = (

        find_skill_matches(

            resume_skills,

            secondary_skills
        )
    )


    # ========================================================
    # SCORES
    # ========================================================

    skill_score = calculate_skill_score(

        matched_skills,

        required_skills
    )


    core_score = calculate_core_score(

        matched_core,

        core_skills
    )


    secondary_score = calculate_secondary_score(

        matched_secondary,

        secondary_skills
    )


    # ========================================================
    # SEMANTIC AI SCORE
    # ========================================================

    try:

        semantic_score = (

            calculate_semantic_similarity(

                resume_text,

                job_description
            )
        )

    except Exception as error:

        print(

            "Semantic matching error:",

            error
        )


        semantic_score = 0.0


    # ========================================================
    # OTHER SCORES
    # ========================================================

    experience_score = (

        calculate_experience_score(

            experience
        )
    )


    education_score = (

        calculate_education_score(

            education
        )
    )


    certification_score = (

        calculate_certification_score(

            certifications
        )
    )


    project_score = (

        calculate_project_score(

            projects
        )
    )


    # ========================================================
    # FINAL AI SCORE
    # ========================================================

    final_score = calculate_final_score(

        core_score,

        secondary_score,

        semantic_score,

        experience_score,

        education_score,

        certification_score,

        project_score
    )


    # ========================================================
    # RETURN RESULT
    # ========================================================

    return {

        "skill_score":
            skill_score,

        "core_score":
            core_score,

        "secondary_score":
            secondary_score,

        "semantic_score":
            semantic_score,

        "experience_score":
            experience_score,

        "education_score":
            education_score,

        "certification_score":
            certification_score,

        "project_score":
            project_score,

        "final_score":
            final_score,

        "matched_skills":
            matched_skills,

        "missing_skills":
            missing_skills,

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
# TEST
# ============================================================

if __name__ == "__main__":

    resume_text = """

    Data Analyst with 2 years of experience.

    Skilled in Python, SQL, Excel and Power BI.

    Developed interactive dashboards and performed
    data analysis projects.
    """


    job_description = """

    We are looking for a Data Analyst with Python,
    SQL and Power BI skills.

    Experience in data analysis, visualization
    and dashboard development is preferred.
    """


    result = match_resume_with_job(

        resume_text,

        job_description,

        [
            "Python",
            "SQL",
            "Excel",
            "Power BI"
        ],

        [
            "Python",
            "SQL",
            "Power BI"
        ],

        [
            "Excel"
        ],

        [
            "2 years experience"
        ],

        [
            "B.Tech Computer Science"
        ],

        [
            "Python Certification"
        ],

        [
            "Sales Dashboard Project"
        ]
    )


    print()
    print("=" * 70)
    print("AI RESUME MATCHING TEST")
    print("=" * 70)

    print()

    print(
        "Core Skill Score:",
        result["core_score"]
    )

    print(
        "Secondary Skill Score:",
        result["secondary_score"]
    )

    print(
        "Semantic AI Score:",
        result["semantic_score"]
    )

    print(
        "Experience Score:",
        result["experience_score"]
    )

    print(
        "Education Score:",
        result["education_score"]
    )

    print(
        "Certification Score:",
        result["certification_score"]
    )

    print(
        "Project Score:",
        result["project_score"]
    )

    print()

    print(
        "FINAL AI SCORE:",
        result["final_score"]
    )

    print()

    print(
        "Matched Skills:",
        result["matched_skills"]
    )

    print(
        "Missing Skills:",
        result["missing_skills"]
    )

    print()

    print(
        "Matched Core Skills:",
        result["matched_core"]
    )

    print(
        "Missing Core Skills:",
        result["missing_core"]
    )

    print()

    print(
        "Matched Secondary Skills:",
        result["matched_secondary"]
    )

    print(
        "Missing Secondary Skills:",
        result["missing_secondary"]
    )

    print()

    print("=" * 70)
    print("TEST COMPLETED")
    print("=" * 70)