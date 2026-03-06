# ui/public/home.py
from ui.ui_helpers import card  
import streamlit as st
from core.navigation import navigate_to
from config.app_config import APP_VERSION

def render():
    with card():
        st.markdown("<h1>AutoOps AI</h1>", unsafe_allow_html=True)
        st.markdown(
            "<p class='muted'>AI-powered Business Operations Intelligence</p>",
            unsafe_allow_html=True
        )

        st.markdown("""
        AutoOps AI helps small and growing businesses track daily operations,
        analyze performance, and receive AI-powered insights to improve
        profitability and decision-making.
        """)

        st.markdown("""
        - Daily revenue & expense tracking  
        - Automated AI insights  
        - Business performance dashboard  
        - Simple Google Sheet backend
        """)

        col1, col2 = st.columns(2)
        with col1:
            if st.button("Login"):
                navigate_to("login")
        with col2:
            if st.button("Register"):
                navigate_to("register")

        st.divider()

        st.markdown(
            f"""
            <p class='muted'>
            📧 support@autoops.ai<br>
            📞 +91-XXXXXXXXXX<br><br>
            Version {APP_VERSION}
            </p>
            """,
            unsafe_allow_html=True
        )
