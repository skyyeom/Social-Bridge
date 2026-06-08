import streamlit as st


def apply_styles() -> None:
    st.markdown(
        """
        <style>
        [data-testid="stSidebar"] {display: none;}
        .main .block-container {max-width: 980px; padding-top: 2rem;}
        .sb-card {border: 1px solid #e6e6e6; border-radius: 18px; padding: 18px; background: #ffffff; box-shadow: 0 2px 10px rgba(0,0,0,0.04);}
        .sb-muted {color: #666; font-size: 0.92rem;}
        </style>
        """,
        unsafe_allow_html=True,
    )
