
from newspaper import Article
from urllib.parse import urlparse


def extract_article(url):

    try:
        # Validate URL
        if not url or not url.startswith(("http://", "https://")):
            print("Invalid article URL.")
            return None

        # Create article object
        article = Article(url)

        # Download and parse article
        article.download()
        article.parse()

        # Extract title and text
        title = article.title.strip() if article.title else ""
        text = article.text.strip() if article.text else ""

        # Extract website domain
        parsed_url = urlparse(url)
        source = parsed_url.hostname

        if source:
            source = source.lower().removeprefix("www.")

        # Check extracted content
        if not text or len(text) < 200:
            print("Article text is missing or too short.")
            return None

        # Return article information
        return {
            "title": title,
            "text": text,
            "source": source,
            "url": url
        }

    except Exception as e:
        print(f"URL extraction error: {e}")
        return None


# Test URL extractor
if __name__ == "__main__":

    url = input("Enter news article URL: ").strip()

    result = extract_article(url)

    if result:

        print("\n========== EXTRACTED ARTICLE ==========")

        print("Title:", result["title"])

        print("Source:", result["source"])

        print("URL:", result["url"])

        print("\nArticle Text:\n")
        print(result["text"])

        print("\n=======================================")

    else:
        print("Article extraction failed.")
