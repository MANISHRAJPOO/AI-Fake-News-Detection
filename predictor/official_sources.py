

OFFICIAL_SOURCES = {
    "CCSU": {
        "name": "Chaudhary Charan Singh University",
        "domain": "ccsuniversity.ac.in",
        "keywords": [
            "ccsu",
            "chaudhary charan singh university",
            "meerut university",
        ],
    },

    "UGC": {
        "name": "University Grants Commission",
        "domain": "ugc.gov.in",
        "keywords": [
            "ugc",
            "university grants commission",
        ],
    },

    "NTA": {
        "name": "National Testing Agency",
        "domain": "nta.ac.in",
        "keywords": [
            "nta",
            "national testing agency",
        ],
    },

    "AICTE": {
        "name": "All India Council for Technical Education",
        "domain": "aicte-india.org",
        "keywords": [
            "aicte",
            "all india council for technical education",
        ],
    },

    "PIB": {
        "name": "Press Information Bureau",
        "domain": "pib.gov.in",
        "keywords": [
            "pib",
            "press information bureau",
        ],
    },

    "MINISTRY_OF_EDUCATION": {
        "name": "Ministry of Education",
        "domain": "education.gov.in",
        "keywords": [
            "ministry of education",
            "education ministry",
        ],
    },
}


def identify_organization(news):

    text = news.lower()

    for key, source in OFFICIAL_SOURCES.items():

        for keyword in source["keywords"]:

            if keyword in text:

                return key, source

    return None, None
