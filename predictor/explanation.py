def generate_explanation(
    prediction,
    confidence,
    similarity,
    source_score,
):
    """
    Generate a human-readable explanation for the prediction.
    """

    reasons = []

    # Explain RoBERTa confidence
    if confidence >= 90:
        reasons.append(
            f"RoBERTa is highly confident ({confidence:.2f}%)."
        )

    elif confidence >= 75:
        reasons.append(
            f"RoBERTa has moderate confidence ({confidence:.2f}%)."
        )

    else:
        reasons.append(
            f"RoBERTa confidence is relatively low ({confidence:.2f}%)."
        )

    # Explain semantic similarity
    if similarity >= 85:
        reasons.append(
            "The submitted news is very similar to recent news articles."
        )

    elif similarity >= 60:
        reasons.append(
            "The submitted news is somewhat similar to recent news articles."
        )

    else:
        reasons.append(
            "Very few recent articles closely match this news."
        )

    # Explain source trust
    if source_score >= 95:
        reasons.append(
            "The best matching article is from a highly trusted news organization."
        )

    elif source_score >= 80:
        reasons.append(
            "The best matching article is from a generally trusted publisher."
        )

    else:
        reasons.append(
            "The best matching source has limited trust information."
        )

    # Overall assessment
    if prediction == "REAL":
        summary = (
            "The submitted news appears credible based on the current AI prediction "
            "and supporting evidence."
        )
    else:
        summary = (
            "The submitted news may require additional verification because the AI "
            "prediction and supporting evidence indicate lower credibility."
        )

    return reasons, summary