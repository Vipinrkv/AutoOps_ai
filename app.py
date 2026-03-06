# app.py

import streamlit as st
from data.businesses_repo import get_by_id
from core.session import get_business
from core.navigation import (
    get_current_page,
    get_available_pages,
    navigate_to,
)
from core.session import clear_session, is_authenticated
from core.session import get_business
from ui.public.home import render as home_ui
from ui.auth.login import render as login_ui
from ui.auth.register import render as register_ui
from ui.business.dashboard import render as dashboard_ui
from ui.business.daily_operations import render as daily_ops_ui
from ui.business.reports import render as reports_ui
from ui.profile.profile_home import render as profile_ui
from ui.profile.add_business import render as add_business_ui
from config.theme import PRIMARY_COLOR
from config.theme import inject_global_css

PAGE_RENDERERS = {
    "home": home_ui,
    "login": login_ui,
    "register": register_ui,
    "dashboard": dashboard_ui,
    "daily_logs": daily_ops_ui,
    "insights": reports_ui,
    "profile": profile_ui,
    "add_business": add_business_ui,
}


def main():
    st.set_page_config(
        page_title="AutoOps AI",
        layout="wide",
    )

    inject_global_css()

    pages = get_available_pages()
    page_key = get_current_page()

    # Auth guard
    if not is_authenticated() and page_key not in ["login", "register", "home"]:
        navigate_to("login")
        return

    # Business selection guard
    if is_authenticated() and page_key in ["dashboard", "daily_logs", "insights"]:
        if not get_business():
            navigate_to("profile")
            return

    if is_authenticated():
        with st.sidebar:
            st.title("AutoOps AI")
            business_id = get_business()
            if business_id:
                business = get_by_id(business_id)
                if business:
                    st.caption(f"🏢 {business.get('business_name')}")

            if st.button("Logout"):
                clear_session()
                navigate_to("login")
            for key, label in pages.items():
                if st.button(label, key=f"nav_{key}"):
                    navigate_to(key)



    renderer = PAGE_RENDERERS.get(page_key)
    if not renderer:
        navigate_to("home")
        return

    renderer()



if __name__ == "__main__":
    main()
