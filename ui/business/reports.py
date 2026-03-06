# ui/business/reports.py

import streamlit as st
import pandas as pd
from core.navigation import navigate_to
from services.insight_service import get_latest_insight, generate_business_insight
from services.daily_log_service import get_daily_logs
from datetime import datetime
from utils.date_utils import format_date_readable

def render():
    if st.button("← Back to Dashboard", key="reports_back"):
        navigate_to("dashboard")
    st.markdown(
        """
        <div class="card">
            <h2>📈 Insights & Reports</h2>
            <p class="muted">Track trends and historical insights</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    logs = get_daily_logs()
    if not logs:
        st.info("Add daily logs first to generate insights.")
        return

    # -------------------------
    # Generate New Insight Button
    # -------------------------
    if st.button("Generate Latest Insight"):
        try:
            insight = generate_business_insight()
            st.success("Latest insight generated!")
        except Exception as e:
            st.error(f"Failed to generate insight: {e}")

    # -------------------------
    # Historical Insights
    # -------------------------
    st.subheader("Historical Insights")
    business_insights = _fetch_all_insights()

    if not business_insights:
        st.info("No insights found yet.")
        return

    # Convert to DataFrame for table & charts
    df = pd.DataFrame(business_insights)
    df["created_at"] = pd.to_datetime(df["created_at"])

    # Show table
    st.dataframe(df[["created_at", "insight_text"]].sort_values(
    by="created_at", ascending=False
))

    # -------------------------
    # Trend Charts
    # -------------------------
    st.subheader("Revenue vs Expenses Trend")
    df_logs = pd.DataFrame(logs)
    df_logs["log_date"] = pd.to_datetime(df_logs["log_date"])
    
    # Parse log_data
    df_logs["revenue"] = df_logs["revenue"].astype(float)
    df_logs["expenses"] = df_logs["expense"].astype(float)
    
    df_logs = df_logs.sort_values(by="log_date")
    chart_data = df_logs[["log_date", "revenue", "expenses"]].set_index("log_date")
    st.line_chart(chart_data)

    st.markdown("✅ Positive trends show growth in revenue over expenses.")
    st.markdown("⚠️ Watch out for spikes in expenses.")

# -------------------------
# Helper Function
# -------------------------
from data.insights_repo import get_by_filter
from core.session import get_business
import json

def _fetch_all_insights():
    business_id = get_business()
    if not business_id:
        return []

    records = get_by_filter({"business_id": business_id})
    if not records:
        return []

    return [
        {
            "created_at": format_date_readable(r.get("created_at")),
            "insight_text": r.get("insight_text", ""),
        }
        for r in records
    ]
