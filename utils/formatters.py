# utils/formatters.py
def format_currency(amount, symbol="₹"):
    """
    Formats a number as currency.
    """
    try:
        return f"{symbol}{float(amount):,.2f}"
    except Exception:
        return f"{symbol}0.00"


def format_percentage(value):
    """
    Formats a decimal as percentage.
    """
    try:
        return f"{float(value):.2f}%"
    except Exception:
        return "0.00%"


def safe_text(value, default="N/A"):
    """
    Returns safe text for UI rendering.
    """
    if value is None or value == "":
        return default
    return str(value)
