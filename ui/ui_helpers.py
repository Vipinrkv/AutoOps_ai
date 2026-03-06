# ui/ui_helpers.py
import streamlit as st

def page_header(title: str, subtitle: str = None, back_action=None):
    cols = st.columns([1, 6])
    with cols[0]:
        if back_action and st.button("← Back"):
            back_action()

    with cols[1]:
        st.markdown(f"## {title}")
        if subtitle:
            st.markdown(f"<p class='muted'>{subtitle}</p>", unsafe_allow_html=True)


def card():
    """
    Streamlit-safe card container
    Usage:
        with card():
            st.write("content")
    """
    return st.container()
