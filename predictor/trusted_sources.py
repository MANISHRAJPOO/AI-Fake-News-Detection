TRUSTED_SOURCES = {
    "Reuters": 100,
    "BBC News": 98,
    "Associated Press": 98,
    "India Today": 97,
    "CNN": 92,
    "The Hindu": 95,
    "The Indian Express": 94,
    "The Times of India": 90,
    "NDTV": 90,
    "Hindustan Times": 89,
    "Al Jazeera": 94,
    "The Guardian": 96,
    "CNBC": 90,
    "ABC News": 90,
    "Fox News": 82,
}


def get_source_score(source):

    if not source:
        return 50

    for name, score in TRUSTED_SOURCES.items():

        if name.lower() == source.strip().lower():
            return score

    return 50 