from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
from app.core.config import MODEL_NAME

tokenizer = None
model = None

def load_model():
    global tokenizer, model
    if tokenizer is None or model is None:
        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)
        model.eval()
    return tokenizer, model
