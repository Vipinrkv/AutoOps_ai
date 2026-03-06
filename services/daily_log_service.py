# services/daily_log_service.py

import uuid
from datetime import datetime
from data.daily_logs_repo import create, get_by_filter
from core.session import get_business, get_user
from config.gsheet_config import (
    COL_ID,
    COL_BUSINESS_ID,
    COL_LOG_DATE,
    COL_CREATED_AT,
)

def add_daily_log(log_date: str, revenue: float, expense: float, notes: str) -> dict:
    business_id = get_business()
    user_id = get_user()

    if not business_id or not user_id:
        raise ValueError("Missing business or user context")

    record = {
        "id": str(uuid.uuid4()),
        "business_id": business_id,
        "log_date": log_date,
        "revenue": revenue,
        "expense": expense,
        "notes": notes,
        "created_at": datetime.utcnow().isoformat(),
    }

    create(record)
    return record


def get_daily_logs() -> list:
    business_id = get_business()
    if not business_id:
        return []

    return get_by_filter({"business_id": business_id})
