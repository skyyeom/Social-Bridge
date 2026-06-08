from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

@dataclass
class SocialSignals:
    signals: Dict[str, float]
    summary: str

SIGNALS: Dict[str, List[str]] = {
    "perceived_rejection": ["답장", "읽씹", "나만", "안 불러", "ignored", "left out", "not invited", "no one texts"],
    "social_avoidance": ["피하", "나가기 싫", "말하기 싫", "avoid", "hide", "stay home"],
    "low_self_confidence": ["못해", "어색", "이상해", "자신", "awkward", "bad at", "not good enough"],
    "indirect_help_request": ["모르겠", "어쩌지", "괜찮을까", "i don't know", "what if"],
    "desire_for_connection": ["친해지고", "친구", "만나고", "connect", "friends", "talk to someone"],
    "self_disclosure": ["사실", "솔직히", "처음 말", "honestly", "to be honest", "i feel"],
}


def detect_social_signals(text: str) -> SocialSignals:
    lower = text.lower()
    scores = {}
    for signal, kws in SIGNALS.items():
        hits = sum(1 for kw in kws if kw.lower() in lower)
        scores[signal] = round(min(1.0, hits / 2), 3)
    active = [name.replace("_", " ") for name, score in scores.items() if score >= 0.5]
    summary = ", ".join(active) if active else "no strong social signal detected"
    return SocialSignals(signals=scores, summary=summary)
