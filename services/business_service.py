# services/business_service.py

import uuid
from datetime import datetime

from data.businesses_repo import (
    create as create_business_repo,
    get_by_filter,
)

from core.session import set_business, get_user

from config.gsheet_config import (
    COL_ID,
    COL_USER_ID,
    COL_BUSINESS_NAME,
    COL_CREATED_AT,
    COL_ACTIVE,
)


# -------------------------
# Create Business
# -------------------------

def create_business(name: str) -> dict:
    """
    Creates a new business for the current user.
    """
    user_id = get_user()
    if not user_id:
        raise ValueError("User not authenticated")

    business_id = str(uuid.uuid4())

    business_data = {
        COL_ID: business_id,
        COL_USER_ID: user_id,
        COL_BUSINESS_NAME: name,
        COL_ACTIVE: 1,
        COL_CREATED_AT: datetime.utcnow().isoformat(),
    }

    create_business_repo(business_data)
    set_business(business_id)

    return business_data


# -------------------------
# List Businesses
# -------------------------

def get_user_businesses() -> list:
    """
    Returns all businesses for current user.
    """
    user_id = get_user()
    if not user_id:
        return []

    return get_by_filter({COL_USER_ID: user_id})


# -------------------------
# Switch Business
# -------------------------

def switch_business(business_id: str):
    user_id = get_user()
    businesses = get_by_filter({COL_USER_ID: user_id})

    if not any(b["id"] == business_id for b in businesses):
        raise ValueError("Unauthorized business access")

    set_business(business_id)
