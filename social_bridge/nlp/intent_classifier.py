from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

from .text_processing import normalize_text

@dataclass
class IntentPrediction:
    label: str
    confidence: float
    scores: Dict[str, float]


INTENT_KEYWORDS: Dict[str, List[str]] = {
    "venting": ["힘들", "답답", "짜증", "속상", "외롭", "lonely", "tired", "upset", "hard"],
    "seeking_advice": ["어떻게", "방법", "조언", "해야", "advice", "should", "how do i", "what can i"],
    "role_play": ["연습", "상황극", "role", "practice", "simulate", "pretend"],
    "conversation_practice": ["대화", "말 걸", "small talk", "conversation", "text them"],
    "friendship_building": ["친구", "친해", "모임", "friend", "meet people", "hang out"],
    "reflection": ["왜", "생각", "느낌", "reflect", "understand myself"],
    "crisis_risk": ["죽고", "자살", "끝내고", "harm myself", "suicide", "kill myself"],
}


def predict_intent(text: str) -> IntentPrediction:
    text_norm = normalize_text(text).lower()
    raw = {label: 0.05 for label in INTENT_KEYWORDS}
    for label, kws in INTENT_KEYWORDS.items():
        for kw in kws:
            if kw.lower() in text_norm:
                raw[label] += 1.0
    total = sum(raw.values()) or 1.0
    scores = {k: round(v / total, 3) for k, v in raw.items()}
    label = max(scores, key=scores.get)
    confidence = scores[label]
    if confidence < 0.25:
        label = "open_chat"
        confidence = 0.45
        scores[label] = confidence
    return IntentPrediction(label=label, confidence=confidence, scores=scores)
