from __future__ import annotations

import streamlit as st

from social_bridge.ui.chat import render_chat
from social_bridge.ui.styles import apply_styles
from social_bridge.ui.survey import render_survey

st.set_page_config(page_title="Social Bridge", page_icon="🌉", layout="centered")
apply_styles()

st.session_state.setdefault("page", "home")

if st.session_state.page == "home":
    st.title("🌉 Social Bridge")
    st.markdown(
        """
        Social Bridge is an AI agent for loneliness support and social-practice training. It combines:

        - LLM dialogue generation
        - Intent and emotion recognition
        - Social signal detection
        - Memory-aware dialogue tracking
        - Human linguistic prediction
        - RAG support resources
        - Safety filtering
        - Role-play simulation
        - Social skill evaluation
        """
    )
    c1, c2 = st.columns(2)
    if c1.button("Start survey", use_container_width=True):
        st.session_state.page = "survey"
        st.rerun()
    if c2.button("Skip to chat", use_container_width=True):
        st.session_state.page = "chat"
        st.rerun()
elif st.session_state.page == "survey":
    render_survey()
else:
    render_chat()
