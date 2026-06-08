from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

from .emotion_classifier import predict_emotion
from .intent_classifier import predict_intent

@dataclass
class HumanLinguisticPrediction:
    next_intent: Dict[str, float]
    next_emotion: Dict[str, float]
    human_like_uncertainty: float
    note: str


def predict_next_state(text: str, history_length: int = 0) -> HumanLinguisticPrediction:
    """Approximate human linguistic prediction.

    This intentionally keeps uncertainty high to avoid overclaiming mental-state inference.
    It predicts likely next intent/emotion from the current utterance and dialogue length.
    """
    intent = predict_intent(text)
    emotion = predict_emotion(text)
    next_intent = {k: round(v * 0.75, 3) for k, v in intent.scores.items()}
    next_emotion = {k: round(v * 0.75, 3) for k, v in emotion.scores.items()}
    uncertainty = round(max(0.15, 0.55 - min(history_length, 8) * 0.03), 3)
    next_intent[intent.label] = round(min(1.0, next_intent.get(intent.label, 0) + 0.15), 3)
    next_emotion[emotion.label] = round(min(1.0, next_emotion.get(emotion.label, 0) + 0.15), 3)
    return HumanLinguisticPrediction(
        next_intent=next_intent,
        next_emotion=next_emotion,
        human_like_uncertainty=uncertainty,
        note="Prediction is probabilistic and should guide support style, not diagnose the user.",
    )
