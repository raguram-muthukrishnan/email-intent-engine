INTENT_KEYWORDS = {
    "Hard Rejection": [
        "not interested", "unsubscribe", "do not contact"
    ],
    "Soft Rejection": [
        "later", "not now", "currently", "revisit"
    ],
    "High Interest": [
        "schedule", "call", "meeting", "demo"
    ],
    "Warm Lead": [
        "details", "pricing", "more information"
    ],
    "Auto Response": [
        "out of office", "automatic reply"
    ]
}

def detect_intent(text: str) -> str:
    for intent, keywords in INTENT_KEYWORDS.items():
        for kw in keywords:
            if kw in text:
                return intent
    return "Cold Neutral"
