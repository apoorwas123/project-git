import re


# ============================================================
# SKILL DATABASE
# ============================================================

SKILLS = [

    "Python",
    "Java",
    "C",
    "C++",
    "C#",
    "JavaScript",
    "TypeScript",
    "R",

    "SQL",
    "MySQL",
    "PostgreSQL",
    "MongoDB",
    "Oracle",

    "Excel",
    "Power BI",
    "Tableau",

    "Pandas",
    "NumPy",
    "Matplotlib",
    "Seaborn",

    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "Data Analytics",
    "Natural Language Processing",
    "NLP",

    "TensorFlow",
    "PyTorch",
    "Scikit-learn",

    "HTML",
    "CSS",
    "React",
    "Angular",
    "Django",
    "Flask",

    "AWS",
    "Azure",
    "Google Cloud",
    "GCP",

    "Git",
    "GitHub",
    "Docker",
    "Kubernetes",

    "Hadoop",
    "Spark",
    "Kafka",
    "Hive",

    "Linux",
    "REST API",
    "REST"
]


# ============================================================
# ANALYZE JOB DESCRIPTION
# ============================================================

def analyze_job_description(
    job_description
):

    if not job_description:

        return {

            "skills": [],

            "core_skills": [],

            "secondary_skills": []
        }


    text = job_description.lower()


    detected_skills = []


    # ========================================================
    # FIND SKILLS
    # ========================================================

    for skill in SKILLS:

        pattern = (

            r"(?<!\w)"

            + re.escape(
                skill.lower()
            )

            + r"(?!\w)"
        )


        if re.search(
            pattern,
            text
        ):

            if skill not in detected_skills:

                detected_skills.append(
                    skill
                )


    # ========================================================
    # DETERMINE CORE SKILLS
    # ========================================================

    core_skills = []


    core_keywords = [

        "required",

        "must have",

        "mandatory",

        "essential",

        "strong knowledge",

        "proficient",

        "expertise",

        "experience with",

        "experience in"
    ]


    for skill in detected_skills:

        skill_lower = skill.lower()


        # Find sentences containing skill
        sentences = re.split(
            r"[.!?\n]",
            job_description
        )


        is_core = False


        for sentence in sentences:

            sentence_lower = (
                sentence.lower()
            )


            if skill_lower in sentence_lower:

                if any(

                    keyword in sentence_lower

                    for keyword in core_keywords
                ):

                    is_core = True

                    break


        if is_core:

            core_skills.append(
                skill
            )


    # ========================================================
    # IF CORE SKILLS NOT DETECTED
    # USE FIRST 50% AS CORE
    # ========================================================

    if not core_skills:

        split_point = max(

            1,

            len(detected_skills)
            // 2
        )


        core_skills = (
            detected_skills[
                :split_point
            ]
        )


    # ========================================================
    # SECONDARY SKILLS
    # ========================================================

    secondary_skills = [

        skill

        for skill in detected_skills

        if skill not in core_skills
    ]


    return {

        "skills":
            detected_skills,

        "core_skills":
            core_skills,

        "secondary_skills":
            secondary_skills
    }