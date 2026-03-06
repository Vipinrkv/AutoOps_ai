# ui/business/daily_operations.py

import streamlit as st
from core.navigation import navigate_to
from services.daily_log_service import add_daily_log
from services.insight_service import generate_business_insight
from utils.validators import require_positive_number
from ui.ui_helpers import page_header, card



def render():
    page_header("Daily Operations", "Log today’s revenue & expenses", lambda: navigate_to("dashboard"))

    with card():
        date = st.date_input("Date")
        revenue = st.number_input("Revenue", min_value=0)
        expenses = st.number_input("Expenses", min_value=0)
        notes = st.text_area("Notes (optional)")

    # --- Save Log & Generate Insight ---
    if st.button("Save Log"):
        try:
            require_positive_number(revenue, "Revenue")
            require_positive_number(expenses, "Expenses")

            log_record = add_daily_log(
                log_date=str(date),
                revenue=revenue,
                expense=expenses,
                notes=notes
            )
        except Exception as e:
            st.error(f"Failed to save daily log: {str(e)}")
            return
        st.success("Daily log saved successfully!")
        
        # 2️⃣ Generate AI Insight immediately
        try:
            insight = generate_business_insight()

            st.subheader("🧠 Latest Business Insight")
            st.write("**Summary:**", insight.get("summary", "N/A"))

            st.write("**Positives:**")
            for p in insight.get("positives", []):
                st.success(p)

            st.write("**Risks:**")
            for r in insight.get("risks", []):
                st.warning(r)

            st.write("**Recommendation:**")
            st.info(insight.get("recommendation", "N/A"))

        except Exception as e:
            st.error(f"Failed to generate insight: {str(e)}")