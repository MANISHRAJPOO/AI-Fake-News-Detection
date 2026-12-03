
import requests
from newspaper import Article
from urllib.parse import urlparse


def extract_article(url):
    try:
        if not url or not url.startswith(("http://", "https://")):
            print("Invalid article URL.")
            return None

        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            ),
            "Accept": "text/html,application/xhtml+xml,"
                      "application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-IN,en;q=0.9",
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        article = Article(url)
        article.set_html(response.text)
        article.parse()

        title = article.title.strip() if article.title else ""
        text = article.text.strip() if article.text else ""

        parsed_url = urlparse(response.url)
        source = parsed_url.hostname

        if source:
            source = source.lower().removeprefix("www.")

        if not text:
            print("No article text extracted.")
            return None

        print("Article extracted:", title)
        print("Text length:", len(text))

        return {
            "title": title,
            "text": text,
            "source": source,
            "url": response.url
        }

    except requests.RequestException as e:
        print("Download error:", e)
        return None

    except Exception as e:
        print("Article extraction error:", e)
        return None
