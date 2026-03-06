# ui/business/dashboard.py

import streamlit as st
from core.navigation import navigate_to
from services.insight_service import get_latest_insight
from services.daily_log_service import get_daily_logs
from analytics.metrics import calculate_growth
from utils.formatters import format_currency
from utils.formatters import format_percentage
from ui.ui_helpers import page_header, card

def render():
    page_header(
    "Business Dashboard",
    "Overview of your business performance",
    lambda: navigate_to("profile")
)



    # --- Show Metrics Summary ---
    logs = get_daily_logs()
    total_logs = len(logs)
    st.subheader("Operations Summary")
    st.write(f"Total Days Logged: {total_logs}")

    if total_logs > 0:
        total_revenue = sum(log.get("revenue", 0) for log in logs)
        total_expenses = sum(log.get("expense", 0) for log in logs)
        growth = calculate_growth(logs)
        col1, col2, col3 = st.columns(3)

        col1.metric("Total Revenue", format_currency(total_revenue))
        col2.metric("Total Expenses", format_currency(total_expenses))
        col3.metric("Net Profit", format_currency(total_revenue - total_expenses))

        with card():
            st.write("**Revenue Growth:**", format_percentage(growth.get("revenue_growth")))
    else:
        st.info("Add daily logs to see metrics.")

    # --- Show Latest AI Insight ---
    insight = get_latest_insight()

    if not insight:
        st.info("No AI insights yet. Add daily logs to generate business insights.")
        return

    st.subheader("🧠 Latest Business Insight")

    st.text(insight.get("insight_text"))
