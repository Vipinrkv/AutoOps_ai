# core/navigation.py

import streamlit as st
from core.session import is_authenticated
from core.session import get_business

# -------------------------
# Page Registry
# -------------------------

PUBLIC_PAGES = {
    "home": "Home",
    "login": "Login",
    "register": "Register",
}


PRIVATE_PAGES = {
    "dashboard": "Dashboard",
    "daily_logs": "Daily Logs",
    "insights": "Insights",
    "profile": "Profile",
    "add_business": "Add Business",  # ✅ ADD
}



# -------------------------
# Routing Logic
# -------------------------

def get_available_pages():
    """
    Returns pages allowed for current user state.
    """
    if not is_authenticated():
        return PUBLIC_PAGES

    # Authenticated but no business selected
    if not get_business():
        return {
            "profile": "Profile",
            "add_business": "Add Business",
        }

    # Authenticated + business selected
    return PRIVATE_PAGES



def navigate_to(page_key: str):
    """
    Sets current page in session and forces rerun.
    """
    st.session_state["current_page"] = page_key
    st.rerun()

def get_current_page():
    """
    Returns current page key.
    Defaults safely based on auth state.
    """
    if "current_page" not in st.session_state:
        if is_authenticated():
            return "profile"
        return "home"


    return st.session_state["current_page"]
