from app.preprocessing.cleaner import clean_email
from app.model.sentiment import analyze_sentiment_batch
from app.rules.intent_rules import detect_intent
from app.actions.mapper import map_action

def analyze_emails(emails: list[str]) -> list[dict]:
    cleaned = [clean_email(e) for e in emails]
    sentiment_results = analyze_sentiment_batch(cleaned)

    final_results = []
    for text, sent in zip(cleaned, sentiment_results):
        intent = detect_intent(text)
        action = map_action(intent)
        
        # Pipeline-level confidence: business decision certainty
        raw_confidence = sent["confidence"]
        
        if intent in ["High Interest", "Hard Rejection"]:
            final_confidence = max(raw_confidence, 0.85)
        elif intent == "Soft Rejection":
            final_confidence = max(raw_confidence, 0.7)
        else:
            final_confidence = raw_confidence

        final_results.append({
            "sentiment": sent["sentiment"],
            "intent": intent,
            "confidence": round(final_confidence, 3),
            "recommended_action": action
        })

    return final_results
