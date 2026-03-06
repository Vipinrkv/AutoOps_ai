# core/session.py

import streamlit as st
from config.app_config import (
    SESSION_USER_ID,
    SESSION_BUSINESS_ID,
    SESSION_AUTHENTICATED,
)


# -------------------------
# User Session
# -------------------------

def set_user(user_id: str):
    st.session_state[SESSION_USER_ID] = user_id
    st.session_state[SESSION_AUTHENTICATED] = True


def get_user():
    return st.session_state.get(SESSION_USER_ID)


def is_authenticated():
    return st.session_state.get(SESSION_AUTHENTICATED, False)


# -------------------------
# Business Session
# -------------------------

def set_business(business_id: str):
    st.session_state[SESSION_BUSINESS_ID] = business_id


def get_business():
    return st.session_state.get(SESSION_BUSINESS_ID)


# -------------------------
# Session Cleanup
# -------------------------

def clear_session():
    st.session_state.pop(SESSION_USER_ID, None)
    st.session_state.pop(SESSION_BUSINESS_ID, None)
    st.session_state.pop(SESSION_AUTHENTICATED, None)
