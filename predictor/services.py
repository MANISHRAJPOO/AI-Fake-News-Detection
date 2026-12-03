
from .ml_model import predict_news
from .keyword_extractor import extract_keywords
from .google_news import search_google_news
from .similarity import calculate_similarity
from .verification import calculate_credibility
from .trusted_sources import get_source_score
from .explanation import generate_explanation
from .final_decision import get_final_verdict
from .evidence import get_top_evidence
from .official_verification import verify_official_source


def verify_news(news):

    # 1. RoBERTa prediction
    prediction, confidence = predict_news(news)
    confidence = round(confidence * 100, 2)

    # 2. Extract keywords
    keywords = extract_keywords(news)
    query = " ".join(keywords)
    

    # 3. Search Google News
    articles = search_google_news(query) if query else []

    # 4. Extract and compare full article text using SBERT
    evidence = get_top_evidence(
        news,
        articles,
        calculate_similarity
    )

    # 5. Find best matching article
    best_article = None
    best_similarity = 0
    best_source_score = 50

    if evidence:

        best_article = evidence[0]
        best_similarity = best_article["score"] / 100

        best_source_score = get_source_score(
            best_article.get("source", "Unknown")
        )

    # 6. Apply similarity threshold
    if best_similarity < 0.60:

        best_article = None
        best_source_score = 50

    # 7. Calculate credibility
    credibility_score, credibility_level = calculate_credibility(
        prediction,
        confidence,
        best_similarity,
        len(evidence)
    )

    if best_similarity < 0.60:

        credibility_level = "NEEDS VERIFICATION"
        credibility_score = min(credibility_score, 50)

    # 8. Generate explanation
    reasons, summary = generate_explanation(
        prediction=prediction,
        confidence=confidence,
        similarity=best_similarity * 100,
        source_score=best_source_score
    )

    # 9. Generate final verdict
    final_verdict = get_final_verdict(
        prediction=prediction,
        confidence=confidence,
        similarity=best_similarity,
        source_score=best_source_score
    )

    # 10. Official source verification
    official_result = verify_official_source(
        news,
        calculate_similarity
    )

    # 11. Return results
    return {
        "prediction": prediction,
        "confidence": confidence,
        "credibility_score": credibility_score,
        "credibility_level": credibility_level,
        "best_similarity": round(best_similarity * 100, 2),
        "best_article": best_article,
        "source_score": best_source_score,
        "reasons": reasons,
        "summary": summary,
        "final_verdict": final_verdict,
        "evidence": evidence,
        **official_result,
    }
