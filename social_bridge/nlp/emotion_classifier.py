from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

@dataclass
class EmotionPrediction:
    label: str
    intensity: float
    scores: Dict[str, float]

EMOTION_KEYWORDS: Dict[str, List[str]] = {
    "loneliness": ["외롭", "혼자", "고립", "lonely", "alone", "isolated", "left out"],
    "anxiety": ["불안", "걱정", "떨려", "무서", "anxious", "nervous", "worried"],
    "sadness": ["슬프", "우울", "눈물", "sad", "depressed", "empty"],
    "shame": ["창피", "부끄", "민망", "shame", "embarrassed", "awkward"],
    "frustration": ["화나", "짜증", "답답", "frustrated", "angry", "annoyed"],
    "hopefulness": ["해보고", "괜찮", "좋아질", "hope", "try", "better"],
    "neutral": [],
}


def predict_emotion(text: str) -> EmotionPrediction:
    lower = text.lower()
    raw = {label: 0.03 for label in EMOTION_KEYWORDS}
    for label, kws in EMOTION_KEYWORDS.items():
        for kw in kws:
            if kw.lower() in lower:
                raw[label] += 1.0
    raw["neutral"] += 0.2
    total = sum(raw.values())
    scores = {k: round(v / total, 3) for k, v in raw.items()}
    label = max(scores, key=scores.get)
    intensity = min(1.0, max(0.1, scores[label] * 1.6))
    return EmotionPrediction(label=label, intensity=round(intensity, 3), scores=scores)
