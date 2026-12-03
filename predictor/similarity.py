from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim

from .model_manager import model_manager

model = model_manager.sbert


def calculate_similarity(user_news, trusted_news):

    user_embedding = model.encode(
        user_news,
        convert_to_tensor=True
    )

    trusted_embedding = model.encode(
        trusted_news,
        convert_to_tensor=True
    )

    similarity = cos_sim(
        user_embedding,
        trusted_embedding
    )

    return float(similarity)