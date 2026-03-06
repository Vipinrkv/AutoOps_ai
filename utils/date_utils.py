# utils/date_utils.py
from datetime import datetime, date


def today_iso() -> str:
    """
    Returns today's date in ISO format (YYYY-MM-DD).
    """
    return date.today().isoformat()


def now_iso() -> str:
    """
    Returns current UTC datetime in ISO format.
    """
    return datetime.utcnow().isoformat()


def parse_iso_date(value: str) -> date:
    """
    Parses ISO date string safely.
    """
    try:
        return datetime.fromisoformat(value).date()
    except Exception:
        raise ValueError("Invalid date format, expected YYYY-MM-DD")


def format_date_readable(value: str) -> str:
    """
    Converts ISO date to human-readable format.
    """
    try:
        return datetime.fromisoformat(value).strftime("%d %b %Y")
    except Exception:
        return value
