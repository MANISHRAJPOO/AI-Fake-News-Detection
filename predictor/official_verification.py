

import feedparser

from urllib.parse import quote
from urllib.parse import urlparse

from .official_sources import identify_organization
from .article_extractor import extract_article


def is_official_domain(url, domain):

    try:
        hostname = urlparse(url).hostname

        if not hostname:
            return False

        hostname = hostname.lower()
        domain = domain.lower()

        return (
            hostname == domain
            or hostname.endswith("." + domain)
        )

    except Exception:
        return False


def search_official_website(news, domain):

    query = quote(f"{news} site:{domain}")

    url = (
        "https://news.google.com/rss/search"
        f"?q={query}&hl=en-IN&gl=IN&ceid=IN:en"
    )

    feed = feedparser.parse(url)

    results = []

    for entry in feed.entries[:10]:

        link = entry.get("link", "")

        # Accept only the selected organization's domain
        if not is_official_domain(link, domain):
            continue

        results.append({
            "title": entry.get("title", "No title"),
            "link": link,
            "published": entry.get("published", "Unknown"),
        })

    return results


def verify_official_source(news, similarity_function):

    organization_key, organization = identify_organization(news)

    # Organization not identified
    if not organization:

        return {
            "official_status": "ORGANIZATION_NOT_IDENTIFIED",
            "official_organization": None,
            "official_website": None,
            "official_evidence": [],
            "official_message": (
                "The organization could not be identified. "
                "No official website was searched."
            ),
        }

    domain = organization["domain"]

    # Search only the identified organization's website
    articles = search_official_website(news, domain)

    evidence = []

    for article in articles:

        full_text = extract_article(article["link"])

        if not full_text:
            continue

        similarity = similarity_function(
            news,
            full_text
        )

        evidence.append({

            "title": article["title"],

            "link": article["link"],

            "published": article["published"],

            "similarity": round(similarity * 100, 2),

            "excerpt": full_text[:500],

        })

    # Highest similarity first
    evidence.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    evidence = evidence[:3]

    if evidence and evidence[0]["similarity"] >= 60:

        status = "POSSIBLE_OFFICIAL_EVIDENCE_FOUND"

        message = (
            "A potentially relevant announcement was found "
            "on the organization's official website. "
            "Manual confirmation is recommended."
        )

    else:

        status = "NO_OFFICIAL_EVIDENCE_FOUND"

        message = (
            "No sufficiently relevant official announcement "
            "was found on the organization's website. "
            "This does not mean the news is false."
        )

    return {

        "official_status": status,

        "official_organization": organization["name"],

        "official_website": "https://" + domain,

        "official_evidence": evidence,

        "official_message": message,

    }
