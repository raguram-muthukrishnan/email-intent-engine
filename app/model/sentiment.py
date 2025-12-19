import torch
import torch.nn.functional as F
from app.model.loader import load_model

LABEL_MAP = {
    0: "negative",
    1: "neutral",
    2: "positive"
}

def analyze_sentiment_batch(texts: list[str]) -> list[dict]:
    tokenizer, model = load_model()

    inputs = tokenizer(
        texts,
        padding=True,
        truncation=True,
        return_tensors="pt"
    )

    with torch.no_grad():
        outputs = model(**inputs)
        probs = F.softmax(outputs.logits, dim=1)
        print("RAW PROBS:", probs.tolist())

    results = []
    for prob in probs:
        score, idx = torch.max(prob, dim=0)
        results.append({
            "sentiment": LABEL_MAP[idx.item()].capitalize(),
            "confidence": round(min(score.item(), 0.95), 3)
        })

    return results
