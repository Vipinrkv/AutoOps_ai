# ui/auth/register.py

import streamlit as st
from services.user_service import register_user
from core.navigation import navigate_to
from ui.ui_helpers import page_header, card


def render():
    page_header("Create Account", "Get started with AutoOps AI", lambda: navigate_to("home"))

    with card():
        name = st.text_input("Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Create Account", use_container_width=True):
            try:
                user = register_user(name, email, password)
                from core.session import set_user
                set_user(user["id"])
                navigate_to("profile")
            except Exception as e:
                st.error(str(e))

    st.write("Already have an account? [Login](#login)")