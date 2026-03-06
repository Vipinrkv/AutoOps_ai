# ui/profile/profile_home.py

import streamlit as st
from services.business_service import get_user_businesses, switch_business
from core.session import get_business
from core.navigation import navigate_to
from services.insight_service import get_latest_insight
from ui.ui_helpers import card

def render():
    with card():
        st.subheader("👤 Profile & Businesses")
        st.markdown("<p class='muted'>Select or create a business to continue</p>", unsafe_allow_html=True)

    businesses = get_user_businesses()
    if not businesses:
        st.info("You have no businesses. Add one first.")
        if st.button("Add Business", key="profile_add_business"):
            navigate_to("add_business")
        return


    
    st.subheader("Your Businesses")

    businesses = get_user_businesses()
    current_business = get_business()

    for b in businesses:
        label = f"{b['business_name']}"
        if st.button(label, use_container_width=True):
            switch_business(b["id"])
            navigate_to("dashboard")

    st.divider()
    if st.button("➕ Add New Business", use_container_width=True):
        navigate_to("add_business")
    


    # Optional: Show current business info
    active_business = next((b for b in businesses if b["id"] == current_business), None)
    if active_business:
        st.markdown(f"**Current Business:** {active_business['business_name']}")

    insight = get_latest_insight()
    if insight:
        st.divider()
        st.subheader("Latest Business Insight")
        st.text(insight.get("insight_text"))
