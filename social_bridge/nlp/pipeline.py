from __future__ import annotations

from typing import Any, Dict

from .emotion_classifier import predict_emotion
from .intent_classifier import predict_intent
from .linguistic_prediction import predict_next_state
from .social_signal_detector import detect_social_signals
from .text_processing import salient_terms


def analyze_user_message(text: str, history_length: int = 0) -> Dict[str, Any]:
    return {
        "intent": predict_intent(text),
        "emotion": predict_emotion(text),
        "social_signals": detect_social_signals(text),
        "salient_terms": salient_terms(text),
        "linguistic_prediction": predict_next_state(text, history_length=history_length),
    }
