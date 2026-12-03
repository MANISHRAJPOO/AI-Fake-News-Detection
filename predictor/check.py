import requests
from newspaper import Article

url = "https://www.hindustantimes.com/india-news/parliament-passes-constitution-amendment-bill-to-implement-delimitation-linked-womens-quota-101796287733683.html"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-IN,en;q=0.9",
}

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )

    print("HTTP Status:", response.status_code)

    response.raise_for_status()

    article = Article(url)
    article.set_html(response.text)
    article.parse()

    print("Title:", article.title)
    print("Text length:", len(article.text))
    print("Article text:", article.text[:500])

except requests.RequestException as e:
    print("Download error:", e)

except Exception as e:
    print("Extraction error:", e)