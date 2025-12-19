ACTION_MAP = {
    "High Interest": "Schedule a call within 48 hours",
    "Warm Lead": "Send details and follow up in 2 days",
    "Cold Neutral": "Follow up in 5–7 days",
    "Soft Rejection": "Follow up after 30 days",
    "Hard Rejection": "Stop communication",
    "Auto Response": "Ignore"
}

def map_action(intent: str) -> str:
    return ACTION_MAP.get(intent, "No action")
