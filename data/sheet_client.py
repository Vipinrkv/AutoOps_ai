# data/sheet_client.py

import gspread
import os
from google.oauth2.service_account import Credentials
import streamlit as st
from config.gsheet_config import SPREADSHEET_NAME


# -------------------------
# Internal Singleton State
# -------------------------

_client = None
_spreadsheet = None


# -------------------------
# Authentication
# -------------------------
@st.cache_resource
def _get_client():
    global _client

    if _client is None:
        scopes = [
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive",
        ]

        creds = Credentials.from_service_account_file(
            os.environ.get("GOOGLE_APPLICATION_CREDENTIALS", "service_account.json"),
            scopes=scopes
        )

        _client = gspread.authorize(creds)

    return _client


def _get_spreadsheet():
    global _spreadsheet

    if _spreadsheet is None:
        client = _get_client()
        _spreadsheet = client.open(SPREADSHEET_NAME)

    return _spreadsheet


# -------------------------
# Public API
# -------------------------

def get_worksheet(tab_name: str):
    """
    Returns a gspread worksheet by tab name.

    Args:
        tab_name (str): Sheet tab name

    Returns:
        gspread.Worksheet
    """
    spreadsheet = _get_spreadsheet()
    return spreadsheet.worksheet(tab_name)

def append_row_by_headers(ws, data: dict):
    headers = ws.row_values(1)

    if not headers:
        raise ValueError(
            f"Sheet '{ws.title}' has no header row. "
            f"Please add column headers in row 1."
        )

    row = [data.get(h, "") for h in headers]
    ws.append_row(row)
