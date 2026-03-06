# utils/validators.py

def require_non_empty(value, field_name):
    if not value or not str(value).strip():
        raise ValueError(f"{field_name} cannot be empty")


def require_positive_number(value, field_name):
    if value is None or value < 0:
        raise ValueError(f"{field_name} must be a positive number")


def require_email_format(email):
    if "@" not in email or "." not in email:
        raise ValueError("Invalid email format")
