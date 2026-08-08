# ============================================================
# OPTIMIZED SCREENING THRESHOLDS
# ============================================================

SHORTLIST_THRESHOLD = 70

REVIEW_THRESHOLD = 45


def get_candidate_status(score):

    try:
        score = float(score)
    except (TypeError, ValueError):
        return "Review"

    if score >= SHORTLIST_THRESHOLD:
        return "Shortlisted"

    elif score >= REVIEW_THRESHOLD:
        return "Review"

    else:
        return "Not Shortlisted"