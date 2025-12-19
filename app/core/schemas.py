from pydantic import BaseModel

class EmailAnalysisResult(BaseModel):
    sentiment: str            # Positive | Neutral | Negative
    intent: str               # High Interest | Warm Lead | Cold Neutral | Soft Rejection | Hard Rejection | Auto Response
    confidence: float         # 0.0 – 1.0
    recommended_action: str
