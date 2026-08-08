import re


# ============================================================
# MASTER SKILL DATABASE
# ============================================================

SKILL_DATABASE = [

    # -------------------------
    # Programming Languages
    # -------------------------

    "Python",
    "Java",
    "C",
    "C++",
    "C#",
    "JavaScript",
    "TypeScript",
    "R",
    "PHP",
    "Ruby",
    "Go",
    "Kotlin",
    "Swift",

    # -------------------------
    # Data Science / AI / ML
    # -------------------------

    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "Data Analytics",
    "Natural Language Processing",
    "NLP",
    "Computer Vision",
    "Generative AI",
    "Large Language Models",
    "LLM",

    # -------------------------
    # Python / ML Libraries
    # -------------------------

    "Pandas",
    "NumPy",
    "Matplotlib",
    "Seaborn",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Keras",
    "OpenCV",
    "NLTK",
    "spaCy",
    "Transformers",
    "Hugging Face",

    # -------------------------
    # Databases
    # -------------------------

    "SQL",
    "MySQL",
    "PostgreSQL",
    "MongoDB",
    "Oracle",
    "SQLite",
    "Redis",
    "Cassandra",

    # -------------------------
    # Visualization
    # -------------------------

    "Power BI",
    "Tableau",
    "Excel",
    "Microsoft Excel",
    "Looker",
    "QlikView",

    # -------------------------
    # Web Development
    # -------------------------

    "HTML",
    "CSS",
    "React",
    "Angular",
    "Vue",
    "Node.js",
    "Express.js",
    "Django",
    "Flask",
    "FastAPI",
    "Spring Boot",
    "REST API",
    "REST",

    # -------------------------
    # Cloud
    # -------------------------

    "AWS",
    "Amazon Web Services",
    "Microsoft Azure",
    "Azure",
    "Google Cloud",
    "GCP",
    "Google Cloud Platform",

    # -------------------------
    # DevOps
    # -------------------------

    "Git",
    "GitHub",
    "GitLab",
    "Docker",
    "Kubernetes",
    "Jenkins",
    "CI/CD",

    # -------------------------
    # Big Data
    # -------------------------

    "Hadoop",
    "Spark",
    "Apache Spark",
    "Hive",
    "Kafka",
    "ETL",
    "Data Warehouse",

    # -------------------------
    # Cybersecurity
    # -------------------------

    "Cybersecurity",
    "Network Security",
    "Ethical Hacking",
    "Cryptography",
    "Penetration Testing",

    # -------------------------
    # Other Technical Skills
    # -------------------------

    "Data Structures",
    "Algorithms",
    "Object Oriented Programming",
    "OOP",
    "DBMS",
    "Operating Systems",
    "Computer Networks",
    "Software Engineering",
    "GitHub",
    "Linux",
    "Windows"
]


# ============================================================
# SKILL ALIASES
# ============================================================

SKILL_ALIASES = {

    "ml": "Machine Learning",

    "ai": "Artificial Intelligence",

    "ds": "Data Science",

    "nlp": "Natural Language Processing",

    "cv": "Computer Vision",

    "llm": "Large Language Models",

    "sklearn": "Scikit-learn",

    "scikit learn": "Scikit-learn",

    "powerbi": "Power BI",

    "power-bi": "Power BI",

    "ms excel": "Excel",

    "microsoft excel": "Excel",

    "postgres": "PostgreSQL",

    "mongo": "MongoDB",

    "node": "Node.js",

    "reactjs": "React",

    "angularjs": "Angular",

    "gcp": "Google Cloud",

    "aws cloud": "AWS",

    "azure cloud": "Azure",

    "github": "GitHub",

    "gitlab": "GitLab",

    "k8s": "Kubernetes",

    "restful api": "REST API",

    "restful": "REST API"
}


# ============================================================
# FIND SKILLS
# ============================================================

def extract_skills(text):

    if not text:

        return []


    text_lower = text.lower()


    detected_skills = []


    # --------------------------------------------------------
    # Search master database
    # --------------------------------------------------------

    for skill in SKILL_DATABASE:

        skill_lower = skill.lower()


        pattern = (
            r"(?<!\w)"
            + re.escape(skill_lower)
            + r"(?!\w)"
        )


        if re.search(
            pattern,
            text_lower
        ):

            if skill not in detected_skills:

                detected_skills.append(
                    skill
                )


    # --------------------------------------------------------
    # Search aliases
    # --------------------------------------------------------

    for alias, standard_skill in (
        SKILL_ALIASES.items()
    ):

        pattern = (
            r"(?<!\w)"
            + re.escape(alias)
            + r"(?!\w)"
        )


        if re.search(
            pattern,
            text_lower
        ):

            if standard_skill not in (
                detected_skills
            ):

                detected_skills.append(
                    standard_skill
                )


    return detected_skills


# ============================================================
# EXTRACT EMAIL
# ============================================================

def extract_email(text):

    if not text:

        return "Not Found"


    pattern = (
        r"[a-zA-Z0-9._%+-]+"
        r"@[a-zA-Z0-9.-]+"
        r"\.[a-zA-Z]{2,}"
    )


    match = re.search(
        pattern,
        text
    )


    if match:

        return match.group(0)


    return "Not Found"


# ============================================================
# EXTRACT PHONE
# ============================================================

def extract_phone(text):

    if not text:

        return "Not Found"


    patterns = [

        r"\+91[\s-]?[6-9]\d{9}",

        r"\b[6-9]\d{9}\b",

        r"\+\d{1,3}[\s-]?\d{7,12}",

        r"\b\d{10}\b"
    ]


    for pattern in patterns:

        match = re.search(
            pattern,
            text
        )


        if match:

            return match.group(0)


    return "Not Found"


# ============================================================
# EXTRACT NAME
# ============================================================

def extract_name(text):

    if not text:

        return "Unknown"


    lines = [

        line.strip()

        for line in text.splitlines()

        if line.strip()
    ]


    # --------------------------------------------------------
    # Common headings to ignore
    # --------------------------------------------------------

    ignored_words = [

        "resume",

        "curriculum vitae",

        "cv",

        "profile",

        "contact",

        "email",

        "phone",

        "mobile",

        "linkedin",

        "github"
    ]


    # --------------------------------------------------------
    # Look at first few lines
    # --------------------------------------------------------

    for line in lines[:10]:

        clean_line = line.strip()


        if len(clean_line) < 2:

            continue


        if len(clean_line) > 60:

            continue


        if any(

            word in clean_line.lower()

            for word in ignored_words
        ):

            continue


        if "@" in clean_line:

            continue


        if re.search(
            r"\d{5,}",
            clean_line
        ):

            continue


        # Name usually has 2-4 words
        words = clean_line.split()


        if 1 <= len(words) <= 4:

            if all(

                re.match(
                    r"^[A-Za-z.\-']+$",
                    word
                )

                for word in words
            ):

                return clean_line


    return "Unknown"


# ============================================================
# EXTRACT EDUCATION
# ============================================================

def extract_education(text):

    if not text:

        return []


    lines = text.splitlines()


    education = []


    education_keywords = [

        "education",

        "b.tech",

        "btech",

        "b.e",

        "bachelor",

        "b.sc",

        "bsc",

        "m.tech",

        "mtech",

        "m.e",

        "master",

        "mba",

        "mca",

        "phd",

        "degree",

        "university",

        "college",

        "institute"
    ]


    for line in lines:

        clean_line = line.strip()


        if not clean_line:

            continue


        lower_line = clean_line.lower()


        if any(

            keyword in lower_line

            for keyword in education_keywords
        ):

            if clean_line not in education:

                education.append(
                    clean_line
                )


    return education[:15]


# ============================================================
# EXTRACT EXPERIENCE
# ============================================================

def extract_experience(text):

    if not text:

        return []


    lines = text.splitlines()


    experience = []


    experience_keywords = [

        "experience",

        "internship",

        "intern",

        "worked",

        "developer",

        "analyst",

        "engineer",

        "manager",

        "associate",

        "trainee",

        "employment",

        "professional experience"
    ]


    for line in lines:

        clean_line = line.strip()


        if not clean_line:

            continue


        lower_line = clean_line.lower()


        if any(

            keyword in lower_line

            for keyword in experience_keywords
        ):

            if clean_line not in experience:

                experience.append(
                    clean_line
                )


    return experience[:20]


# ============================================================
# EXTRACT PROJECTS
# ============================================================

def extract_projects(text):

    if not text:

        return []


    lines = text.splitlines()


    projects = []


    project_keywords = [

        "project",

        "projects",

        "developed",

        "built",

        "implemented",

        "designed",

        "created",

        "application",

        "system"
    ]


    for line in lines:

        clean_line = line.strip()


        if not clean_line:

            continue


        lower_line = clean_line.lower()


        if any(

            keyword in lower_line

            for keyword in project_keywords
        ):

            if clean_line not in projects:

                projects.append(
                    clean_line
                )


    return projects[:20]


# ============================================================
# EXTRACT CERTIFICATIONS
# ============================================================

def extract_certifications(text):

    if not text:

        return []


    lines = text.splitlines()


    certifications = []


    certification_keywords = [

        "certification",

        "certified",

        "certificate",

        "coursera",

        "udemy",

        "infosys",

        "nptel",

        "cisco",

        "great learning",

        "linkedin learning",

        "google certificate",

        "aws certified",

        "microsoft certified"
    ]


    for line in lines:

        clean_line = line.strip()


        if not clean_line:

            continue


        lower_line = clean_line.lower()


        if any(

            keyword in lower_line

            for keyword in certification_keywords
        ):

            if clean_line not in certifications:

                certifications.append(
                    clean_line
                )


    return certifications[:20]


# ============================================================
# COMPLETE INFORMATION EXTRACTION
# ============================================================

def extract_information(text):

    information = {

        "name":
            extract_name(text),

        "email":
            extract_email(text),

        "phone":
            extract_phone(text),

        "skills":
            extract_skills(text),

        "education":
            extract_education(text),

        "experience":
            extract_experience(text),

        "projects":
            extract_projects(text),

        "certifications":
            extract_certifications(text)
    }


    return information