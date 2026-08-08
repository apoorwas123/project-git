# ============================================================
# SEMANTIC RESUME-JD MATCHER
# ============================================================

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# ============================================================
# LOAD MODEL
# ============================================================

MODEL_NAME = "all-MiniLM-L6-v2"

model = SentenceTransformer(
    MODEL_NAME
)


# ============================================================
# CALCULATE SIMILARITY
# ============================================================

def calculate_semantic_similarity(
    resume_text,
    job_description
):

    if not resume_text:

        return 0.0


    if not job_description:

        return 0.0


    # --------------------------------------------------------
    # CREATE EMBEDDINGS
    # --------------------------------------------------------

    resume_embedding = model.encode(

        [resume_text],

        convert_to_numpy=True
    )


    job_embedding = model.encode(

        [job_description],

        convert_to_numpy=True
    )


    # --------------------------------------------------------
    # COSINE SIMILARITY
    # --------------------------------------------------------

    similarity = cosine_similarity(

        resume_embedding,

        job_embedding
    )[0][0]


    # --------------------------------------------------------
    # CONVERT TO PERCENTAGE
    # --------------------------------------------------------

    score = similarity * 100


    # --------------------------------------------------------
    # KEEP BETWEEN 0 AND 100
    # --------------------------------------------------------

    score = max(

        0,

        min(
            score,
            100
        )
    )


    return round(
        score,
        2
    )


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    resume = """

    Data Analyst with experience in Python,
    SQL, Excel and Power BI.

    Developed interactive dashboards and
    performed data analysis.
    """


    job = """

    We are looking for a Data Analyst
    with Python, SQL and Power BI skills.

    The candidate should have experience
    in data visualization and dashboard
    development.
    """


    score = calculate_semantic_similarity(

        resume,

        job
    )


    print()
    print("=" * 60)
    print("SEMANTIC MATCHING TEST")
    print("=" * 60)

    print()

    print(
        f"Semantic Similarity: {score}%"
    )

    print()

    print(
        "Test completed successfully."
    )