
from .article_extractor import extract_article


def get_top_evidence(news, articles, similarity_function):
    evidence = []

    for article in articles:
        extracted = extract_article(article.get("link"))

        if not extracted:
            continue

        full_text = extracted.get("text", "")

        if not full_text:
            continue

        score = similarity_function(news, full_text)

        evidence.append({
            "title": article.get("title") or extracted.get("title"),
            "link": extracted.get("url") or article.get("link"),
            "published": article.get("published", "Unknown"),
            "source": article.get("source") or extracted.get("source"),
            "score": round(score * 100, 2),
            "excerpt": full_text[:300]
        })

    evidence.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return evidence[:5]
