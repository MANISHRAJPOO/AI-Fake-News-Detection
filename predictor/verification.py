def calculate_credibility(
    roberta_prediction,
    roberta_confidence,
    similarity_score,
    matched_articles,
):
    """
    Calculate an overall credibility assessment.

    roberta_prediction : "REAL" or "FAKE"
    roberta_confidence : 0–100
    similarity_score   : 0–1
    matched_articles   : integer
    """

    score = 0

    # RoBERTa contribution
    if roberta_prediction == "REAL":
        score += roberta_confidence * 0.4

    else:
        score += (100 - roberta_confidence) * 0.4

    # Similarity contribution
    score += similarity_score * 100 * 0.4

    # Number of matching articles
    score += min(matched_articles, 5) * 4

    # Final category
    if score >= 80:
        status = "HIGH"

    elif score >= 60:
        status = "MEDIUM"

    else:
        status = "LOW"

    return round(score, 2), status