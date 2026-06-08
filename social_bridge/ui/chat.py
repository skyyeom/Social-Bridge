from __future__ import annotations

import streamlit as st

from social_bridge.agent.dialogue_agent import DialogueAgent
from social_bridge.evaluation.social_skill_evaluator import evaluate_response
from social_bridge.memory.dialogue_memory import DialogueState, update_dialogue_state
from social_bridge.nlp.pipeline import analyze_user_message
from social_bridge.rag.knowledge_base import KnowledgeBase
from social_bridge.roleplay.scenarios import SCENARIOS
from social_bridge.safety.safety_layer import check_safety


def init_chat_state() -> None:
    st.session_state.setdefault("chat_history", [])
    st.session_state.setdefault("dialogue_state", DialogueState())
    st.session_state.setdefault("mode", "supportive_chat")
    st.session_state.setdefault("scenario", None)
    st.session_state.setdefault("analysis_history", [])
    st.session_state.setdefault("evaluation_history", [])
    st.session_state.setdefault("agent", DialogueAgent())
    st.session_state.setdefault("kb", KnowledgeBase())


def render_status_panel() -> None:
    state: DialogueState = st.session_state.dialogue_state
    c1, c2, c3 = st.columns(3)
    c1.metric("Progress", f"{state.progress_score}/100")
    c2.metric("Readiness", state.readiness)
    c3.metric("Turns", state.turn_count)
    st.progress(state.progress_score / 100)

    with st.expander("NLP / Memory state", expanded=False):
        st.json(state.to_dict())


def render_chat() -> None:
    init_chat_state()
    st.title("🌉 Social Bridge")
    st.caption("Memory-aware social-practice chatbot with NLP analysis, RAG grounding, safety filtering, and role-play.")

    mode_col, scenario_col = st.columns([1, 2])
    with mode_col:
        mode = st.radio("Mode", ["supportive_chat", "role_play"], index=0 if st.session_state.mode == "supportive_chat" else 1)
        st.session_state.mode = mode
    with scenario_col:
        if st.session_state.mode == "role_play":
            st.session_state.scenario = st.selectbox("Scenario", list(SCENARIOS.keys()))
        else:
            st.session_state.scenario = None

    render_status_panel()

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_text = st.chat_input("메시지를 입력하세요 / Type your message")
    if not user_text:
        return

    st.session_state.chat_history.append({"role": "user", "content": user_text})
    with st.chat_message("user"):
        st.markdown(user_text)

    safety = check_safety(user_text)
    analysis = analyze_user_message(user_text, history_length=len(st.session_state.chat_history))
    resources = st.session_state.kb.retrieve(user_text + " " + analysis["social_signals"].summary)
    st.session_state.dialogue_state = update_dialogue_state(st.session_state.dialogue_state, analysis, user_text)
    st.session_state.analysis_history.append(analysis)

    reply = st.session_state.agent.generate(
        user_text=user_text,
        chat_history=st.session_state.chat_history,
        analysis=analysis,
        resources=resources,
        state=st.session_state.dialogue_state,
        survey_result=st.session_state.get("survey_result"),
        mode=st.session_state.mode,
        scenario=st.session_state.scenario,
        safety_override=safety.response_override,
    )

    evaluation = evaluate_response(user_text, reply)
    st.session_state.evaluation_history.append(evaluation)
    st.session_state.chat_history.append({"role": "assistant", "content": reply})

    with st.chat_message("assistant"):
        st.markdown(reply)

    with st.expander("Latest NLP analysis", expanded=True):
        st.write("Intent:", analysis["intent"])
        st.write("Emotion:", analysis["emotion"])
        st.write("Social signals:", analysis["social_signals"])
        st.write("Salient terms:", analysis["salient_terms"])
        st.write("Human linguistic prediction:", analysis["linguistic_prediction"])
        st.write("Retrieved resources:", [r.title for r in resources])
        st.write("Response evaluation:", evaluation)

    st.rerun()
