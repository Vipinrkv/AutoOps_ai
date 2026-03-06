# config/theme.py

# -------------------------
# Colors
# -------------------------

PRIMARY_COLOR = "#1F2937"   # Dark gray-blue
SECONDARY_COLOR = "#3B82F6" # Blue
SUCCESS_COLOR = "#10B981"
WARNING_COLOR = "#F59E0B"
ERROR_COLOR = "#EF4444"


# -------------------------
# Layout
# -------------------------

MAX_CONTENT_WIDTH = "1200px"


# -------------------------
# Typography
# -------------------------

FONT_FAMILY = "sans serif"

def inject_global_css():
    import streamlit as st

    st.markdown(
        """
        <style>
        /* Page width */
        .block-container {
            max-width: 1200px;
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        /* Typography */
        h1, h2, h3, h4 {
            font-weight: 600;
        }

        /* Card component */
        .card {
            padding: 1.5rem;
            border-radius: 12px;
            background-color: #111827;
            border: 1px solid #1F2937;
            margin-bottom: 1rem;
        }

        /* Muted text */
        .muted {
            color: #9CA3AF;
            font-size: 0.9rem;
        }

        /* Buttons */
        .stButton > button {
            background-color: #1F2937;
            color: white;
            border-radius: 8px;
            height: 2.6rem;
        }

        .stButton > button:hover {
            opacity: 0.9;
        }

        .st-container.card {
            padding: 1.5rem;
            border-radius: 12px;
            background-color: #111827;
            border: 1px solid #1F2937;
            margin-bottom: 1rem;
        }

        .stButton > button {
            width: 100%;
            font-weight: 500;
        }

        div[data-testid="stVerticalBlock"] > div:has(> .card-content) {
            padding: 1.5rem;
            border-radius: 12px;
            background-color: #111827;
            border: 1px solid #1F2937;
            margin-bottom: 1rem;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

