# ui/business/settings.py
import streamlit as st
from core.session import get_business
from data.businesses_repo import get_by_id


def render():
    st.header("Business Settings")

    business_id = get_business()
    if not business_id:
        st.warning("No active business selected.")
        return

    business = get_by_id(business_id)
    if not business:
        st.error("Business not found.")
        return

    st.subheader("Business Information")
    st.write(f"**Business Name:** {business.get('business_name')}")
    st.write(f"**Created At:** {business.get('created_at')}")

    st.divider()

    st.info("⚙️ More settings (tax, currency, users, roles) will be available here in future versions.")
