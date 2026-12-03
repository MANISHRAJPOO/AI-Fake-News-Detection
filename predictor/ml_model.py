import torch
from transformers import RobertaTokenizer, RobertaForSequenceClassification
from pathlib import Path
from .model_manager import model_manager



BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "fake_news_roberta_model"

tokenizer = model_manager.tokenizer

model = model_manager.roberta


def load_model():
    """
    Load the tokenizer and model only once.
    """

    global tokenizer
    global model

    if tokenizer is None or model is None:

        print("Loading RoBERTa model...")

        tokenizer = RobertaTokenizer.from_pretrained(MODEL_PATH)

        model = RobertaForSequenceClassification.from_pretrained(MODEL_PATH)

        model.eval()

        print("Model loaded successfully.")


def predict_news(news):

    load_model()

    inputs = tokenizer(
        news,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=512
    )

    with torch.no_grad():
        outputs = model(**inputs)

    probabilities = torch.softmax(outputs.logits, dim=1)

    predicted_class = torch.argmax(probabilities, dim=1).item()

    confidence = probabilities[0][predicted_class].item()

    label = "REAL" if predicted_class == 0 else "FAKE"

    return label, confidence