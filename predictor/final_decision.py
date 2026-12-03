def get_final_verdict(
    prediction,
    confidence,
    similarity,
    source_score,
):

    # No supporting evidence
    if similarity < 0.30:
          return "NEEDS VERIFICATION"

    # Case 1: Strong evidence of real news
    if (
        prediction == "REAL"
        and confidence >= 85
        and similarity >= 0.70
        and source_score >= 80
    ):
        return "LIKELY REAL"

    # Case 2: Strong evidence of fake news
    if (
        prediction == "FAKE"
        and confidence >= 85
        and similarity < 0.40
    ):
        return "LIKELY FAKE"

    # Case 3: No supporting evidence
    if similarity < 0.40 and source_score < 80:
        return "NEEDS VERIFICATION"

    # Default
    return "NEEDS VERIFICATION"