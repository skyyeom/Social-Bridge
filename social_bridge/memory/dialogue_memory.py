from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List

@dataclass
class UserProfile:
    social_confidence: float = 0.45
    loneliness_level: float = 0.35
    conversation_skill: float = 0.45
    preferred_topics: List[str] = field(default_factory=list)
    emotional_history: List[str] = field(default_factory=list)
    intent_history: List[str] = field(default_factory=list)
    salient_memory: List[str] = field(default_factory=list)

@dataclass
class DialogueState:
    turn_count: int = 0
    readiness: str = "initial"
    progress_score: int = 20
    last_intent: str = "open_chat"
    last_emotion: str = "neutral"
    last_social_signal: str = "none"
    profile: UserProfile = field(default_factory=UserProfile)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def update_dialogue_state(state: DialogueState, analysis: Dict[str, Any], user_text: str) -> DialogueState:
    state.turn_count += 1
    state.last_intent = analysis["intent"].label
    state.last_emotion = analysis["emotion"].label
    state.last_social_signal = analysis["social_signals"].summary
    state.profile.intent_history.append(state.last_intent)
    state.profile.emotional_history.append(state.last_emotion)

    for term, score in analysis.get("salient_terms", []):
        if score >= 0.55 and term not in state.profile.salient_memory:
            state.profile.salient_memory.append(term)
    state.profile.salient_memory = state.profile.salient_memory[-20:]

    if state.last_emotion == "loneliness":
        state.profile.loneliness_level = min(1.0, state.profile.loneliness_level + 0.08)
    elif state.last_emotion in {"hopefulness", "neutral"}:
        state.profile.loneliness_level = max(0.0, state.profile.loneliness_level - 0.03)

    if state.last_intent in {"role_play", "conversation_practice", "friendship_building"}:
        state.profile.conversation_skill = min(1.0, state.profile.conversation_skill + 0.04)
        state.profile.social_confidence = min(1.0, state.profile.social_confidence + 0.03)

    state.progress_score = int(
        20
        + 35 * state.profile.conversation_skill
        + 25 * state.profile.social_confidence
        - 20 * state.profile.loneliness_level
        + min(20, state.turn_count * 2)
    )
    state.progress_score = max(0, min(100, state.progress_score))
    if state.progress_score >= 75:
        state.readiness = "ready"
    elif state.progress_score >= 45:
        state.readiness = "progressing"
    else:
        state.readiness = "initial"
    return state
