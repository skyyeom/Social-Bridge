from __future__ import annotations

from typing import Any, Dict, List


def build_system_prompt(survey_result: Dict[str, Any] | None, mode: str, scenario: str | None) -> str:
    survey = survey_result or {}
    return f"""
You are Social Bridge, a supportive social-practice AI agent.
Your goal is to reduce loneliness by helping the user practice realistic social interaction.

Rules:
- Do not diagnose or replace professional care.
- Validate emotion before giving advice.
- Ask at most one gentle follow-up question.
- Give one concrete social-practice step when useful.
- If there is safety risk, prioritize crisis support.
- Use Korean if the user writes Korean, English if the user writes English.

User survey context:
{survey}

Current mode: {mode}
Current role-play scenario: {scenario or 'none'}
""".strip()


def build_context_block(analysis: Dict[str, Any], retrieved_resources: List[Any], state: Any) -> str:
    resources = "\n".join([f"- {r.title}: {r.content}" for r in retrieved_resources]) or "No retrieved resources."
    salient = ", ".join([t for t, _ in analysis.get("salient_terms", [])]) or "none"
    return f"""
NLP analysis:
- intent: {analysis['intent'].label} ({analysis['intent'].confidence})
- emotion: {analysis['emotion'].label} ({analysis['emotion'].intensity})
- social signals: {analysis['social_signals'].summary}
- salient terms: {salient}
- predicted next intent: {analysis['linguistic_prediction'].next_intent}
- predicted next emotion: {analysis['linguistic_prediction'].next_emotion}
- uncertainty: {analysis['linguistic_prediction'].human_like_uncertainty}

Dialogue state:
- readiness: {state.readiness}
- progress score: {state.progress_score}
- memory anchors: {state.profile.salient_memory[-8:]}

Retrieved grounding resources:
{resources}
""".strip()
