import feedparser
from urllib.parse import quote, urlparse
from googlenewsdecoder import gnewsdecoder


def resolve_google_news_url(url):
    try:
        if "news.google.com" not in urlparse(url).hostname:
            return url

        result = gnewsdecoder(
            url,
            interval=1,
            timeout=15
        )

        if result.get("success"):
            decoded_url = result.get("decoded_url")

            if not decoded_url:
                return None

            parsed = urlparse(decoded_url)

            if parsed.scheme not in ("http", "https"):
                return None

            if parsed.hostname and "google.com" in parsed.hostname:
                return None

            print("Resolved publisher URL:", decoded_url)
            return decoded_url

        print("Google News decoding failed:", result.get("message"))
        return None

    except Exception as e:
        print("Google News decoding error:", e)
        return None


def search_google_news(query):
    if not query:
        return []

    encoded_query = quote(query)

    url = (
        f"https://news.google.com/rss/search?"
        f"q={encoded_query}&hl=en-IN&gl=IN&ceid=IN:en"
    )

    feed = feedparser.parse(url)
    articles = []

    for entry in feed.entries[:10]:
        google_link = entry.get("link", "")

        if not google_link:
            continue

        original_link = resolve_google_news_url(google_link)

        if not original_link:
            continue

        articles.append({
            "title": entry.get("title", "Unknown"),
            "link": original_link,
            "published": entry.get("published", "Unknown"),
            "source": entry.get("source", {}).get(
                "title", "Unknown"
            )
        })

    print("Successfully resolved articles:", len(articles))

    return articles