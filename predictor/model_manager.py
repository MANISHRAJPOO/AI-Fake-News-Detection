import torch
import spacy

from pathlib import Path

from transformers import (
    RobertaTokenizer,
    RobertaForSequenceClassification,
)

from sentence_transformers import SentenceTransformer


BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "fake_news_roberta_model"


class ModelManager:

    _instance = None

    def __new__(cls):

        if cls._instance is None:

            cls._instance = super().__new__(cls)

            cls._instance.initialize()

        return cls._instance

    def initialize(self):

        print("Loading AI Models...")

        # RoBERTa
        self.tokenizer = RobertaTokenizer.from_pretrained(MODEL_PATH)

        self.roberta = RobertaForSequenceClassification.from_pretrained(
            MODEL_PATH
        )

        self.roberta.eval()

        # SBERT
        self.sbert = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        # spaCy
        self.nlp = spacy.load(
            "en_core_web_sm"
        )

        print("All AI models loaded.")



model_manager = ModelManager()