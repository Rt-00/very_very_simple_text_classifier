from typing import Dict

POSITIVE_WORDS = {"good", "great", "excellent", "awesome", "love"}
NEGATIVE_WORDS = {"bad", "terrible", "awful", "hate", "poor"}


def analyze_text(text: str) -> Dict:
    words = set(text.lower().split())

    pos = len(words & POSITIVE_WORDS)
    neg = len(words & NEGATIVE_WORDS)

    if pos > neg:
        return {"label": "positive", "score": pos / (pos + neg + 1)}
    elif neg > pos:
        return {"label": "negative", "score": neg / (pos + neg + 1)}
    else:
        return {"label": "neutral", "score": 0.5}
