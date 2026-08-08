import streamlit as st
import os
import sys
import tempfile
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)


# ============================================================
# PROJECT PATHS
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

SRC_PATH = os.path.join(
    BASE_DIR,
    "src"
)

if SRC_PATH not in sys.path:
    sys.path.insert(
        0,
        SRC_PATH
    )


# ============================================================
# PROJECT IMPORTS
# ============================================================

from resume_parser import (
    extract_resume_text
)

from information_extractor import (
    extract_information
)

from jd_analyzer import (
    analyze_job_description
)

from matcher import (
    match_resume_with_job
)

from explainability import (
    generate_explanation
)

from database import (
    create_tables,
    insert_candidate,
    insert_screening_result,
    get_screening_results,
    candidate_already_exists
)


# ============================================================
# FAIRNESS IMPORT
# ============================================================

try:

    from evaluation.fairness_check import (
        check_resume_fairness
    )

    FAIRNESS_AVAILABLE = True

except Exception as error:

    FAIRNESS_AVAILABLE = False
    FAIRNESS_ERROR = str(error)


# ============================================================
# DATABASE INITIALIZATION
# ============================================================

create_tables()


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="AI Resume Screening",
    page_icon="🤖",
    layout="wide"
)


# ============================================================
# LOAD OPTIMIZED THRESHOLDS
# ============================================================

DEFAULT_SHORTLISTED_THRESHOLD = 70
DEFAULT_REVIEW_THRESHOLD = 45

shortlisted_threshold = DEFAULT_SHORTLISTED_THRESHOLD
review_threshold = DEFAULT_REVIEW_THRESHOLD

threshold_file = os.path.join(
    BASE_DIR,
    "evaluation",
    "best_thresholds.txt"
)

if os.path.exists(threshold_file):

    try:

        with open(
            threshold_file,
            "r",
            encoding="utf-8"
        ) as file:

            threshold_text = file.read()

        for line in threshold_text.splitlines():

            line = line.strip()

            if not line:
                continue

            if ":" in line:

                key, value = line.split(
                    ":",
                    1
                )

                key = key.strip().lower()
                value = value.strip()

                try:

                    numeric_value = float(value)

                    if (
                        "shortlist"
                        in key
                    ):

                        shortlisted_threshold = (
                            numeric_value
                        )

                    elif (
                        "review"
                        in key
                    ):

                        review_threshold = (
                            numeric_value
                        )

                except ValueError:

                    pass

    except Exception:

        shortlisted_threshold = (
            DEFAULT_SHORTLISTED_THRESHOLD
        )

        review_threshold = (
            DEFAULT_REVIEW_THRESHOLD
        )


# ============================================================
# SAFETY CHECK
# ============================================================

if review_threshold >= shortlisted_threshold:

    shortlisted_threshold = (
        DEFAULT_SHORTLISTED_THRESHOLD
    )

    review_threshold = (
        DEFAULT_REVIEW_THRESHOLD
    )


# ============================================================
# STATUS FUNCTION
# ============================================================

def predict_status(score):

    try:
        score = float(score)
    except Exception:
        score = 0

    if score >= shortlisted_threshold:

        return "Shortlisted"

    elif score >= review_threshold:

        return "Review"

    else:

        return "Not Shortlisted"


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: 700;
        text-align: center;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        margin-bottom: 30px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">'
    '🤖 AI Resume Screening System'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'NLP-powered Resume Analysis, Ranking '
    '& Responsible AI'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title(
    "⚙️ Recruiter Panel"
)

page = st.sidebar.radio(
    "Choose an option",
    [
        "Screen Resumes",
        "Previous Results",
        "Model Evaluation",
        "Fairness Audit"
    ]
)


# ============================================================
# SHOW ACTIVE THRESHOLDS
# ============================================================

st.sidebar.markdown("---")

st.sidebar.subheader(
    "🎯 AI Decision Thresholds"
)

st.sidebar.metric(
    "Shortlisted",
    f"≥ {shortlisted_threshold:g}%"
)

st.sidebar.metric(
    "Review",
    f"{review_threshold:g}% – {shortlisted_threshold - 1:g}%"
)

st.sidebar.metric(
    "Not Shortlisted",
    f"< {review_threshold:g}%"
)

st.sidebar.caption(
    "Thresholds are loaded from "
    "evaluation/best_thresholds.txt"
)


# ============================================================
# SCREEN RESUMES
# ============================================================

if page == "Screen Resumes":

    st.header(
        "📋 Job Information"
    )

    job_title = st.text_input(
        "Job Title",
        value="Data Analyst"
    )

    job_description = st.text_area(
        "Paste Job Description",
        height=250,
        placeholder=(
            "Example:\n"
            "Required Python and SQL. "
            "Strong knowledge of Power BI. "
            "Excel and Tableau are preferred."
        )
    )

    st.header(
        "📄 Upload Candidate Resumes"
    )

    uploaded_files = st.file_uploader(
        "Upload PDF or DOCX resumes",
        type=[
            "pdf",
            "docx"
        ],
        accept_multiple_files=True
    )

    screen_button = st.button(
        "🚀 Screen Resumes",
        type="primary",
        use_container_width=True
    )


    # ========================================================
    # SCREENING
    # ========================================================

    if screen_button:

        if not job_description.strip():

            st.error(
                "Please enter a job description."
            )

            st.stop()


        if not uploaded_files:

            st.error(
                "Please upload at least one resume."
            )

            st.stop()


        # ====================================================
        # JOB ANALYSIS
        # ====================================================

        with st.spinner(
            "Analyzing job description..."
        ):

            try:

                job_information = (
                    analyze_job_description(
                        job_description
                    )
                )

            except Exception as error:

                st.error(
                    f"Job description analysis failed: "
                    f"{error}"
                )

                st.stop()


        job_skills = job_information.get(
            "skills",
            []
        )

        detected_core_skills = (
            job_information.get(
                "core_skills",
                []
            )
        )

        detected_secondary_skills = (
            job_information.get(
                "secondary_skills",
                []
            )
        )


        # ====================================================
        # DETECTED SKILLS
        # ====================================================

        st.subheader(
            "🔎 AI-Detected Job Skills"
        )

        if job_skills:

            st.info(
                " • ".join(
                    job_skills
                )
            )

        else:

            st.warning(
                "No recognized skills detected."
            )


        # ====================================================
        # CORE / SECONDARY
        # ====================================================

        col1, col2 = st.columns(2)

        with col1:

            st.subheader(
                "🎯 AI Core Skills"
            )

            if detected_core_skills:

                st.success(
                    " • ".join(
                        detected_core_skills
                    )
                )

            else:

                st.info(
                    "No core skills detected."
                )


        with col2:

            st.subheader(
                "➕ AI Secondary Skills"
            )

            if detected_secondary_skills:

                st.info(
                    " • ".join(
                        detected_secondary_skills
                    )
                )

            else:

                st.info(
                    "No secondary skills detected."
                )


        # ====================================================
        # RECRUITER CONFIRMATION
        # ====================================================

        st.subheader(
            "🎯 Confirm Required Skills"
        )

        st.caption(
            "Select mandatory skills. "
            "All remaining detected skills "
            "will be treated as secondary."
        )

        selected_core_skills = st.multiselect(
            "Mandatory / Core Skills",
            options=job_skills,
            default=[
                skill
                for skill in detected_core_skills
                if skill in job_skills
            ]
        )

        selected_secondary_skills = [
            skill
            for skill in job_skills
            if skill not in selected_core_skills
        ]


        fc1, fc2 = st.columns(2)

        with fc1:

            st.write(
                "**Final Core Skills:**"
            )

            if selected_core_skills:

                st.success(
                    " • ".join(
                        selected_core_skills
                    )
                )

            else:

                st.warning(
                    "No core skills selected."
                )


        with fc2:

            st.write(
                "**Final Secondary Skills:**"
            )

            if selected_secondary_skills:

                st.info(
                    " • ".join(
                        selected_secondary_skills
                    )
                )

            else:

                st.info(
                    "No secondary skills."
                )


        # ====================================================
        # PROCESS RESUMES
        # ====================================================

        results = []

        progress = st.progress(0)

        total_files = len(
            uploaded_files
        )


        for index, uploaded_file in enumerate(
            uploaded_files
        ):

            # =================================================
            # TEMP FILE
            # =================================================

            suffix = os.path.splitext(
                uploaded_file.name
            )[1]

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=suffix
            ) as temp_file:

                temp_file.write(
                    uploaded_file.getbuffer()
                )

                temp_path = temp_file.name


            # =================================================
            # EXTRACT TEXT
            # =================================================

            try:

                resume_text = (
                    extract_resume_text(
                        temp_path
                    )
                )

            except Exception as error:

                st.error(
                    f"Error reading "
                    f"{uploaded_file.name}: "
                    f"{error}"
                )

                try:

                    os.remove(
                        temp_path
                    )

                except:

                    pass

                continue


            if (
                not resume_text
                or
                resume_text.strip()
                == "File not found."
            ):

                st.warning(
                    f"Could not extract text "
                    f"from {uploaded_file.name}"
                )

                try:

                    os.remove(
                        temp_path
                    )

                except:

                    pass

                continue


            # =================================================
            # INFORMATION EXTRACTION
            # =================================================

            try:

                information = (
                    extract_information(
                        resume_text
                    )
                )

            except Exception as error:

                st.error(
                    f"Information extraction "
                    f"failed: {error}"
                )

                try:

                    os.remove(
                        temp_path
                    )

                except:

                    pass

                continue


            candidate_name = information.get(
                "name",
                "Unknown"
            )

            candidate_email = information.get(
                "email",
                "Not Found"
            )

            candidate_phone = information.get(
                "phone",
                "Not Found"
            )

            resume_skills = information.get(
                "skills",
                []
            )

            experience = information.get(
                "experience",
                []
            )

            education = information.get(
                "education",
                []
            )

            certifications = information.get(
                "certifications",
                []
            )

            projects = information.get(
                "projects",
                []
            )


            # =================================================
            # AI MATCHING
            # =================================================

            try:

                with st.spinner(
                    f"Analyzing "
                    f"{uploaded_file.name}..."
                ):

                    match_result = (
                        match_resume_with_job(
                            resume_text,
                            job_description,
                            resume_skills,
                            selected_core_skills,
                            selected_secondary_skills,
                            experience,
                            education,
                            certifications,
                            projects
                        )
                    )

            except Exception as error:

                st.error(
                    f"Matching failed: "
                    f"{error}"
                )

                try:

                    os.remove(
                        temp_path
                    )

                except:

                    pass

                continue


            # =================================================
            # SCORES
            # =================================================

            skill_score = match_result.get(
                "skill_score",
                0
            )

            core_score = match_result.get(
                "core_score",
                0
            )

            secondary_score = match_result.get(
                "secondary_score",
                0
            )

            semantic_score = match_result.get(
                "semantic_score",
                0
            )

            experience_score = match_result.get(
                "experience_score",
                0
            )

            education_score = match_result.get(
                "education_score",
                0
            )

            certification_score = (
                match_result.get(
                    "certification_score",
                    0
                )
            )

            project_score = match_result.get(
                "project_score",
                0
            )

            final_score = match_result.get(
                "final_score",
                0
            )

            matched_skills = match_result.get(
                "matched_skills",
                []
            )

            missing_skills = match_result.get(
                "missing_skills",
                []
            )

            matched_core = match_result.get(
                "matched_core",
                []
            )

            missing_core = match_result.get(
                "missing_core",
                []
            )

            matched_secondary = match_result.get(
                "matched_secondary",
                []
            )

            missing_secondary = match_result.get(
                "missing_secondary",
                []
            )


            # =================================================
            # FAIRNESS
            # =================================================

            if FAIRNESS_AVAILABLE:

                try:

                    fairness_result = (
                        check_resume_fairness(
                            resume_text,
                            candidate_name
                        )
                    )

                    fairness_score = (
                        fairness_result[
                            "fairness_score"
                        ]
                    )

                    fairness_level = (
                        fairness_result[
                            "fairness_level"
                        ]
                    )

                    sensitive_information = (
                        fairness_result[
                            "detected_information"
                        ]
                    )

                except Exception:

                    fairness_score = 100

                    fairness_level = (
                        "Audit Unavailable"
                    )

                    sensitive_information = {}

            else:

                fairness_score = 100

                fairness_level = (
                    "Audit Unavailable"
                )

                sensitive_information = {}


            # =================================================
            # EXPLAINABILITY
            # =================================================

            try:

                explanation = (
                    generate_explanation(
                        final_score=final_score,
                        skill_score=skill_score,
                        semantic_score=semantic_score,
                        experience_score=experience_score,
                        education_score=education_score,
                        certification_score=certification_score,
                        matched_skills=matched_skills,
                        missing_skills=missing_skills
                    )
                )

            except Exception:

                explanation = {
                    "recommendation":
                        "Needs Recruiter Review",

                    "strengths":
                        [],

                    "weaknesses":
                        []
                }


            recommendation = explanation.get(
                "recommendation",
                "Needs Recruiter Review"
            )

            strengths = explanation.get(
                "strengths",
                []
            )

            weaknesses = explanation.get(
                "weaknesses",
                []
            )


            # =================================================
            # OPTIMIZED STATUS
            # =================================================

            status = predict_status(
                final_score
            )


            # =================================================
            # DATABASE
            # =================================================

            try:

                candidate_id = insert_candidate(
                    name=candidate_name,
                    email=candidate_email,
                    phone=candidate_phone,
                    resume_file=uploaded_file.name,
                    skills=resume_skills,
                    education=education,
                    experience=experience,
                    projects=projects,
                    certifications=certifications
                )

                insert_screening_result(
                    candidate_id=candidate_id,
                    job_title=job_title,
                    skill_score=skill_score,
                    semantic_score=semantic_score,
                    final_score=final_score,
                    matched_skills=matched_skills,
                    missing_skills=missing_skills,
                    status=status
                )

            except Exception as error:

                st.warning(
                    f"Database issue: {error}"
                )


            # =================================================
            # RESULT
            # =================================================

            results.append({

                "Candidate":
                    candidate_name,

                "Email":
                    candidate_email,

                "Phone":
                    candidate_phone,

                "Resume":
                    uploaded_file.name,

                "Core Skill Score":
                    core_score,

                "Secondary Skill Score":
                    secondary_score,

                "Skill Score":
                    skill_score,

                "Semantic Score":
                    semantic_score,

                "Experience Score":
                    experience_score,

                "Education Score":
                    education_score,

                "Certification Score":
                    certification_score,

                "Project Score":
                    project_score,

                "Final Score":
                    final_score,

                "Matched Core Skills":
                    ", ".join(
                        matched_core
                    ),

                "Missing Core Skills":
                    ", ".join(
                        missing_core
                    ),

                "Matched Secondary Skills":
                    ", ".join(
                        matched_secondary
                    ),

                "Missing Secondary Skills":
                    ", ".join(
                        missing_secondary
                    ),

                "Matched Skills":
                    ", ".join(
                        matched_skills
                    ),

                "Missing Skills":
                    ", ".join(
                        missing_skills
                    ),

                "Recommendation":
                    recommendation,

                "Strengths":
                    ", ".join(
                        strengths
                    ),

                "Weaknesses":
                    ", ".join(
                        weaknesses
                    ),

                "Fairness Score":
                    fairness_score,

                "Fairness Level":
                    fairness_level,

                "Sensitive Information":
                    ", ".join(
                        sensitive_information.keys()
                    ),

                "Status":
                    status
            })


            # =================================================
            # DELETE TEMP FILE
            # =================================================

            try:

                os.remove(
                    temp_path
                )

            except:

                pass


            progress.progress(
                int(
                    (
                        (index + 1)
                        / total_files
                    )
                    * 100
                )
            )


        # ====================================================
        # RESULTS
        # ====================================================

        if not results:

            st.error(
                "No resumes could be processed."
            )

            st.stop()


        df = pd.DataFrame(
            results
        )


        df = df.sort_values(
            "Final Score",
            ascending=False
        )


        df.insert(
            0,
            "Rank",
            range(
                1,
                len(df) + 1
            )
        )


        # ====================================================
        # SUMMARY
        # ====================================================

        st.header(
            "📊 Screening Summary"
        )

        total = len(df)

        shortlisted = len(
            df[
                df["Status"]
                ==
                "Shortlisted"
            ]
        )

        review = len(
            df[
                df["Status"]
                ==
                "Review"
            ]
        )

        not_shortlisted = len(
            df[
                df["Status"]
                ==
                "Not Shortlisted"
            ]
        )

        average_score = round(
            df["Final Score"].mean(),
            2
        )


        c1, c2, c3, c4, c5 = (
            st.columns(5)
        )


        c1.metric(
            "Candidates",
            total
        )

        c2.metric(
            "Shortlisted",
            shortlisted
        )

        c3.metric(
            "Review",
            review
        )

        c4.metric(
            "Not Shortlisted",
            not_shortlisted
        )

        c5.metric(
            "Average Score",
            f"{average_score}%"
        )


        # ====================================================
        # THRESHOLD INFORMATION
        # ====================================================

        st.info(
            f"🎯 Optimized decision rules: "
            f"**{shortlisted_threshold:g}%+ = Shortlisted**, "
            f"**{review_threshold:g}%–"
            f"{shortlisted_threshold - 1:g}% = Review**, "
            f"**below {review_threshold:g}% = Not Shortlisted**."
        )


        # ====================================================
        # RANKING
        # ====================================================

        st.header(
            "🏆 Candidate Ranking"
        )

        ranking_columns = [

            "Rank",

            "Candidate",

            "Email",

            "Core Skill Score",

            "Secondary Skill Score",

            "Semantic Score",

            "Experience Score",

            "Education Score",

            "Certification Score",

            "Project Score",

            "Final Score",

            "Fairness Level",

            "Status"
        ]


        st.dataframe(
            df[
                ranking_columns
            ],
            use_container_width=True,
            hide_index=True
        )


        # ====================================================
        # SCORE CHART
        # ====================================================

        st.subheader(
            "📈 Candidate Score Comparison"
        )

        score_chart = px.bar(
            df,
            x="Candidate",
            y="Final Score",
            color="Status",
            title="AI Resume Screening Scores"
        )

        score_chart.update_layout(
            yaxis_range=[
                0,
                100
            ]
        )

        score_chart.add_hline(
            y=shortlisted_threshold,
            line_dash="dash",
            annotation_text=(
                f"Shortlisted ≥ "
                f"{shortlisted_threshold:g}%"
            )
        )

        score_chart.add_hline(
            y=review_threshold,
            line_dash="dash",
            annotation_text=(
                f"Review ≥ "
                f"{review_threshold:g}%"
            )
        )

        st.plotly_chart(
            score_chart,
            use_container_width=True
        )


        # ====================================================
        # CANDIDATE DETAILS
        # ====================================================

        st.header(
            "🔍 Candidate Details"
        )


        for _, candidate in df.iterrows():

            with st.expander(
                f"Rank {candidate['Rank']} | "
                f"{candidate['Candidate']} | "
                f"{candidate['Final Score']}% | "
                f"{candidate['Status']}"
            ):

                d1, d2 = st.columns(2)


                with d1:

                    st.write(
                        "**Email:**",
                        candidate["Email"]
                    )

                    st.write(
                        "**Phone:**",
                        candidate["Phone"]
                    )

                    st.write(
                        "**Status:**",
                        candidate["Status"]
                    )

                    st.write(
                        "**Recommendation:**",
                        candidate["Recommendation"]
                    )


                with d2:

                    st.metric(
                        "AI Match Score",
                        f"{candidate['Final Score']}%"
                    )

                    st.metric(
                        "Fairness Audit",
                        str(
                            candidate[
                                "Fairness Score"
                            ]
                        )
                    )


                st.write(
                    "### 🎯 Skill Analysis"
                )


                if candidate[
                    "Matched Skills"
                ]:

                    st.success(
                        "Matched: "
                        +
                        candidate[
                            "Matched Skills"
                        ]
                    )


                if candidate[
                    "Missing Skills"
                ]:

                    st.warning(
                        "Missing: "
                        +
                        candidate[
                            "Missing Skills"
                        ]
                    )


                if candidate[
                    "Matched Core Skills"
                ]:

                    st.success(
                        "Core Skills Matched: "
                        +
                        candidate[
                            "Matched Core Skills"
                        ]
                    )


                if candidate[
                    "Missing Core Skills"
                ]:

                    st.warning(
                        "Core Skills Missing: "
                        +
                        candidate[
                            "Missing Core Skills"
                        ]
                    )


                st.write(
                    "### 🧠 Explainable AI"
                )

                st.info(
                    "The candidate score is based on "
                    "job-relevant skills, semantic similarity, "
                    "experience, education, certifications "
                    "and projects."
                )


                if candidate[
                    "Strengths"
                ]:

                    st.success(
                        "Strengths: "
                        +
                        candidate[
                            "Strengths"
                        ]
                    )


                if candidate[
                    "Weaknesses"
                ]:

                    st.warning(
                        "Weaknesses: "
                        +
                        candidate[
                            "Weaknesses"
                        ]
                    )


                st.write(
                    "### ⚖️ Fairness Audit"
                )


                if candidate[
                    "Fairness Level"
                ] == "Low Bias Risk":

                    st.success(
                        "✅ Low Bias Risk"
                    )

                elif candidate[
                    "Fairness Level"
                ] == "Moderate Bias Risk":

                    st.warning(
                        "⚠️ Moderate Bias Risk"
                    )

                elif candidate[
                    "Fairness Level"
                ] == "High Bias Risk":

                    st.error(
                        "🚨 High Bias Risk"
                    )

                else:

                    st.info(
                        "Fairness audit unavailable."
                    )


                if candidate[
                    "Sensitive Information"
                ]:

                    st.warning(
                        "Potentially sensitive "
                        "information detected: "
                        +
                        candidate[
                            "Sensitive Information"
                        ]
                    )

                else:

                    st.success(
                        "No potentially sensitive "
                        "attributes detected."
                    )


        # ====================================================
        # DOWNLOAD
        # ====================================================

        st.header(
            "📥 Download Results"
        )

        st.download_button(
            "Download Screening Results",
            df.to_csv(
                index=False
            ),
            "candidate_screening_results.csv",
            "text/csv",
            use_container_width=True
        )


# ============================================================
# PREVIOUS RESULTS
# ============================================================

elif page == "Previous Results":

    st.header(
        "🗄️ Previous Screening Results"
    )

    try:

        database_results = (
            get_screening_results()
        )

    except Exception as error:

        st.error(
            f"Database error: {error}"
        )

        st.stop()


    if not database_results:

        st.info(
            "No previous screening results."
        )

    else:

        columns = [

            "Candidate",

            "Email",

            "Job Title",

            "Skill Score",

            "Semantic Score",

            "Final Score",

            "Matched Skills",

            "Missing Skills",

            "Status",

            "Screening Date"
        ]


        history_df = pd.DataFrame(
            database_results,
            columns=columns
        )


        history_df = history_df.sort_values(
            "Final Score",
            ascending=False
        )


        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )


        chart = px.bar(
            history_df,
            x="Candidate",
            y="Final Score",
            color="Status",
            title="Previous Candidate Scores"
        )


        chart.update_layout(
            yaxis_range=[
                0,
                100
            ]
        )


        chart.add_hline(
            y=shortlisted_threshold,
            line_dash="dash",
            annotation_text=(
                f"Shortlisted ≥ "
                f"{shortlisted_threshold:g}%"
            )
        )


        chart.add_hline(
            y=review_threshold,
            line_dash="dash",
            annotation_text=(
                f"Review ≥ "
                f"{review_threshold:g}%"
            )
        )


        st.plotly_chart(
            chart,
            use_container_width=True
        )


# ============================================================
# MODEL EVALUATION
# ============================================================

elif page == "Model Evaluation":

    st.header(
        "📊 Model Evaluation"
    )


    # ========================================================
    # THRESHOLD INFORMATION
    # ========================================================

    st.subheader(
        "🎯 Optimized Thresholds"
    )


    tc1, tc2 = st.columns(2)


    tc1.metric(
        "Shortlisted Threshold",
        f"{shortlisted_threshold:g}%"
    )


    tc2.metric(
        "Review Threshold",
        f"{review_threshold:g}%"
    )


    st.info(
        "These thresholds were obtained from "
        "the threshold optimization process."
    )


    evaluation_file = os.path.join(
        BASE_DIR,
        "evaluation",
        "evaluation_data.csv"
    )


    if not os.path.exists(
        evaluation_file
    ):

        st.warning(
            "evaluation_data.csv not found."
        )

        st.info(
            "Run this first:"
        )

        st.code(
            "python evaluation\\evaluate_model.py"
        )

        st.stop()


    eval_df = pd.read_csv(
        evaluation_file
    )


    required = [

        "candidate",

        "expected_status",

        "ai_score"
    ]


    missing = [

        column

        for column in required

        if column not in eval_df.columns
    ]


    if missing:

        st.error(
            "Missing columns: "
            +
            ", ".join(missing)
        )

        st.stop()


    # ========================================================
    # APPLY OPTIMIZED THRESHOLDS
    # ========================================================

    eval_df[
        "predicted_status"
    ] = eval_df[
        "ai_score"
    ].apply(
        predict_status
    )


    y_true = eval_df[
        "expected_status"
    ].astype(str).str.strip()


    y_pred = eval_df[
        "predicted_status"
    ].astype(str).str.strip()


    labels = [

        "Shortlisted",

        "Review",

        "Not Shortlisted"
    ]


    accuracy = accuracy_score(
        y_true,
        y_pred
    )


    precision = precision_score(
        y_true,
        y_pred,
        labels=labels,
        average="weighted",
        zero_division=0
    )


    recall = recall_score(
        y_true,
        y_pred,
        labels=labels,
        average="weighted",
        zero_division=0
    )


    f1 = f1_score(
        y_true,
        y_pred,
        labels=labels,
        average="weighted",
        zero_division=0
    )


    e1, e2, e3, e4 = (
        st.columns(4)
    )


    e1.metric(
        "Accuracy",
        f"{accuracy * 100:.2f}%"
    )


    e2.metric(
        "Precision",
        f"{precision * 100:.2f}%"
    )


    e3.metric(
        "Recall",
        f"{recall * 100:.2f}%"
    )


    e4.metric(
        "F1 Score",
        f"{f1 * 100:.2f}%"
    )


    # ========================================================
    # CONFUSION MATRIX
    # ========================================================

    st.subheader(
        "🎯 Confusion Matrix"
    )


    cm = confusion_matrix(
        y_true,
        y_pred,
        labels=labels
    )


    cm_df = pd.DataFrame(
        cm,
        index=labels,
        columns=labels
    )


    st.dataframe(
        cm_df,
        use_container_width=True
    )


    fig, ax = plt.subplots(
        figsize=(8, 6)
    )


    ax.imshow(
        cm
    )


    ax.set_title(
        "AI Resume Screening Confusion Matrix"
    )


    ax.set_xlabel(
        "Predicted"
    )


    ax.set_ylabel(
        "Actual"
    )


    ax.set_xticks(
        range(len(labels))
    )


    ax.set_xticklabels(
        labels,
        rotation=20
    )


    ax.set_yticks(
        range(len(labels))
    )


    ax.set_yticklabels(
        labels
    )


    for i in range(
        len(labels)
    ):

        for j in range(
            len(labels)
        ):

            ax.text(
                j,
                i,
                cm[i, j],
                ha="center",
                va="center"
            )


    plt.tight_layout()


    st.pyplot(
        fig
    )


    # ========================================================
    # THRESHOLD RESULTS
    # ========================================================

    threshold_results_file = os.path.join(
        BASE_DIR,
        "evaluation",
        "threshold_results.csv"
    )


    if os.path.exists(
        threshold_results_file
    ):

        st.subheader(
            "🔬 Threshold Optimization Results"
        )

        threshold_df = pd.read_csv(
            threshold_results_file
        )

        st.dataframe(
            threshold_df.head(10),
            use_container_width=True,
            hide_index=True
        )


    # ========================================================
    # EVALUATION DATA
    # ========================================================

    st.subheader(
        "📋 Evaluation Data"
    )


    st.dataframe(
        eval_df,
        use_container_width=True,
        hide_index=True
    )


    st.download_button(
        "📥 Download Evaluation Results",
        eval_df.to_csv(
            index=False
        ),
        "model_evaluation.csv",
        "text/csv",
        use_container_width=True
    )


# ============================================================
# FAIRNESS AUDIT
# ============================================================

elif page == "Fairness Audit":

    st.header(
        "⚖️ Fairness & Bias Audit"
    )


    if not FAIRNESS_AVAILABLE:

        st.error(
            "Fairness module could not be imported."
        )

        st.code(
            FAIRNESS_ERROR
        )

        st.info(
            "Make sure evaluation/fairness_check.py "
            "exists."
        )

        st.stop()


    st.info(
        "This is a bias-risk audit. "
        "It checks for potentially sensitive "
        "information in resumes. It is not a "
        "scientifically validated fairness metric."
    )


    evaluation_file = os.path.join(
        BASE_DIR,
        "evaluation",
        "evaluation_data.csv"
    )


    if not os.path.exists(
        evaluation_file
    ):

        st.warning(
            "evaluation_data.csv not found."
        )

        st.stop()


    fairness_df = pd.read_csv(
        evaluation_file
    )


    if "resume_text" not in fairness_df.columns:

        st.warning(
            "resume_text column is missing."
        )

        st.info(
            "Add a resume_text column to "
            "evaluation_data.csv."
        )

        st.stop()


    fairness_results = []


    for index, row in (
        fairness_df.iterrows()
    ):

        candidate_name = row.get(
            "candidate",
            f"Candidate_{index + 1}"
        )


        result = check_resume_fairness(
            row[
                "resume_text"
            ],
            candidate_name
        )


        detected = result[
            "detected_information"
        ]


        fairness_results.append({

            "Candidate":
                candidate_name,

            "Fairness Score":
                result[
                    "fairness_score"
                ],

            "Fairness Level":
                result[
                    "fairness_level"
                ],

            "Sensitive Information":
                ", ".join(
                    detected.keys()
                )
        })


    fairness_results_df = pd.DataFrame(
        fairness_results
    )


    # ========================================================
    # SUMMARY
    # ========================================================

    average_score = round(
        fairness_results_df[
            "Fairness Score"
        ].mean(),
        2
    )


    low_risk = len(
        fairness_results_df[
            fairness_results_df[
                "Fairness Level"
            ]
            ==
            "Low Bias Risk"
        ]
    )


    moderate_risk = len(
        fairness_results_df[
            fairness_results_df[
                "Fairness Level"
            ]
            ==
            "Moderate Bias Risk"
        ]
    )


    high_risk = len(
        fairness_results_df[
            fairness_results_df[
                "Fairness Level"
            ]
            ==
            "High Bias Risk"
        ]
    )


    f1, f2, f3, f4 = (
        st.columns(4)
    )


    f1.metric(
        "Average Audit Score",
        average_score
    )


    f2.metric(
        "Low Risk",
        low_risk
    )


    f3.metric(
        "Moderate Risk",
        moderate_risk
    )


    f4.metric(
        "High Risk",
        high_risk
    )


    # ========================================================
    # RESULTS
    # ========================================================

    st.subheader(
        "📋 Fairness Results"
    )


    st.dataframe(
        fairness_results_df,
        use_container_width=True,
        hide_index=True
    )


    # ========================================================
    # CHART
    # ========================================================

    risk_counts = (
        fairness_results_df[
            "Fairness Level"
        ]
        .value_counts()
        .reset_index()
    )


    risk_counts.columns = [
        "Risk Level",
        "Candidates"
    ]


    risk_chart = px.bar(
        risk_counts,
        x="Risk Level",
        y="Candidates",
        title="Bias Risk Distribution"
    )


    st.plotly_chart(
        risk_chart,
        use_container_width=True
    )


    # ========================================================
    # DOWNLOAD
    # ========================================================

    st.download_button(
        "📥 Download Fairness Audit",
        fairness_results_df.to_csv(
            index=False
        ),
        "fairness_audit.csv",
        "text/csv",
        use_container_width=True
    )