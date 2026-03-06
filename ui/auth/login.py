# ui/auth/login.py
import streamlit as st
from services.user_service import login_user
from core.navigation import navigate_to
from ui.ui_helpers import page_header, card

def render():
    page_header("Login", "Access your account", lambda: navigate_to("home"))

    with card():
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Login", use_container_width=True):
            try:
                login_user(email, password)
                navigate_to("profile")
            except Exception as e:
                st.error(str(e))
