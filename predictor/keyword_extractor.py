
from .model_manager import model_manager

nlp = model_manager.nlp


def extract_keywords(text):

    if not text or not text.strip():
        return []

    doc = nlp(text)

    keywords = []

    # Extract important named entities first
    for ent in doc.ents:

        if ent.label_ in [
            "ORG",
            "PERSON",
            "GPE",
            "EVENT",
            "PRODUCT",
            "WORK_OF_ART"
        ]:

            entity = ent.text.strip()

            if entity and entity.lower() not in [
                word.lower() for word in keywords
            ]:
                keywords.append(entity)

    # Extract important nouns and proper nouns
    for token in doc:

        if (
            token.pos_ in ["NOUN", "PROPN"]
            and not token.is_stop
            and token.is_alpha
            and len(token.text) > 2
        ):

            word = token.text.strip()

            if word.lower() not in [
                item.lower() for item in keywords
            ]:
                keywords.append(word)

    # Return up to 12 keywords
    return keywords[:12]
