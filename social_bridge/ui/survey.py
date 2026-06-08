from __future__ import annotations

import streamlit as st


def render_survey() -> None:
    st.title("Social Bridge 시작 설문")
    st.caption("진단용이 아니라 대화 스타일과 안전 수준을 조정하기 위한 초기 정보입니다.")

    with st.form("survey_form"):
        language = st.radio("선호 언어", ["한국어", "English"], horizontal=True)
        occupation = st.text_input("직업 또는 현재 상태", placeholder="예: 대학생, 취업준비생, 직장인")
        goal = st.selectbox(
            "가장 연습하고 싶은 영역",
            ["친구 만들기", "스몰토크", "도움 요청하기", "갈등 상황에서 말하기", "외로움 다루기", "면접/발표 대화"],
        )
        symptoms = {
            "loneliness": st.slider("외로움", 0, 5, 2),
            "anxiety": st.slider("사회적 불안", 0, 5, 2),
            "confidence": st.slider("대화 자신감", 0, 5, 2),
        }
        support_style = st.selectbox("원하는 응답 스타일", ["따뜻하게 공감", "구체적인 조언", "역할놀이 중심", "짧고 실용적으로"])
        submitted = st.form_submit_button("대화 시작")

    if submitted:
        st.session_state.survey_result = {
            "language": language,
            "occupation": occupation,
            "goal": goal,
            "symptoms": symptoms,
            "support_style": support_style,
        }
        st.session_state.page = "chat"
        st.rerun()
