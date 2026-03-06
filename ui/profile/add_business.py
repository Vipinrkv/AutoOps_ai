# ui/profile/add_business.py

import streamlit as st
from services.business_service import create_business
from core.navigation import navigate_to
from utils.validators import require_non_empty

def render():
    if st.button("← Back to Profile", key="add_business_back"):
        navigate_to("profile")

    st.header("Add New Business")

    business_name = st.text_input("Business Name")

    if st.button("Create Business"):
        try:
            require_non_empty(business_name, "Business name")

            create_business(business_name)

            st.success("Business created successfully!")
            navigate_to("dashboard")

        except Exception as e:
            st.error(str(e))
