from __future__ import annotations

import os
from typing import Any, Dict, List, Optional

try:
    import streamlit as st
except Exception:  # pragma: no cover
    st = None

try:
    from openai import OpenAI
except Exception:  # pragma: no cover
    OpenAI = None

from .prompting import build_context_block, build_system_prompt


class DialogueAgent:
    def __init__(self, model: str = "gpt-4o-mini") -> None:
        self.model = model
        self.client = self._build_client()

    def _build_client(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if st is not None:
            try:
                api_key = st.secrets.get("OPENAI_API_KEY", api_key)
            except Exception:
                pass
        if OpenAI and api_key:
            return OpenAI(api_key=api_key)
        return None

    def generate(
        self,
        user_text: str,
        chat_history: List[Dict[str, str]],
        analysis: Dict[str, Any],
        resources: List[Any],
        state: Any,
        survey_result: Optional[Dict[str, Any]] = None,
        mode: str = "supportive_chat",
        scenario: Optional[str] = None,
        safety_override: Optional[str] = None,
    ) -> str:
        if safety_override:
            return safety_override

        system_prompt = build_system_prompt(survey_result, mode, scenario)
        context_block = build_context_block(analysis, resources, state)

        if self.client is None:
            return self._fallback_reply(user_text, analysis, resources, mode, scenario)

        messages = [{"role": "system", "content": system_prompt}]
        messages.extend(chat_history[-8:])
        messages.append({"role": "system", "content": context_block})
        messages.append({"role": "user", "content": user_text})

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.65,
        )
        return response.choices[0].message.content or "응답을 생성하지 못했어요."

    def _fallback_reply(self, user_text: str, analysis: Dict[str, Any], resources: List[Any], mode: str, scenario: Optional[str]) -> str:
        emotion = analysis["emotion"].label
        intent = analysis["intent"].label
        resource_hint = resources[0].content if resources else "작은 한 단계부터 연습해도 괜찮아요."
        if mode == "role_play" and scenario:
            return (
                f"좋아요. 지금은 '{scenario}' 상황으로 연습해볼게요. 먼저 짧게 한 문장으로 시작해보세요. "
                f"예: '안녕하세요, 혹시 지금 대화해도 괜찮을까요?'\n\n"
                f"피드백 기준은 명확성, 부담 없는 표현, 후속 질문이에요."
            )
        return (
            f"말해줘서 고마워요. 지금 메시지에서는 '{emotion}' 감정과 '{intent}' 의도가 보여요. "
            f"먼저 그 감정을 바로 해결하려 하기보다, 안전한 작은 대화 목표 하나를 잡아볼 수 있어요.\n\n"
            f"추천 연습: {resource_hint}\n\n"
            f"지금 상황에서 가장 부담이 적은 첫 문장 하나를 같이 만들어볼까요?"
        )
