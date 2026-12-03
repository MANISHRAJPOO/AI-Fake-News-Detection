import re


def extract_claims(text):
    """
    Split text into individual claims.
    """

    claims = re.split(r"[.!?]+", text)

    claims = [claim.strip() for claim in claims if claim.strip()]

    return claims