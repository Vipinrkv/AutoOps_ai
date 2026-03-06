# services/user_service.py

import uuid
from datetime import datetime

from data.users_repo import (
    create as create_user,
    get_by_filter,
)
from services.business_service import get_user_businesses, switch_business
from core.auth import hash_password, verify_password
from core.session import set_user

from config.gsheet_config import (
    COL_ID,
    COL_USER_EMAIL,
    COL_USER_PASSWORD,
    COL_CREATED_AT,
    COL_USER_ACTIVE,
)


# -------------------------
# Registration
# -------------------------

def register_user(name: str, email: str, password: str) -> dict:
    """
    Registers a new user.
    """
    existing = get_by_filter({COL_USER_EMAIL: email})
    if existing:
        raise ValueError("User already exists")

    user_id = str(uuid.uuid4())

    user_data = {
        COL_ID: user_id,
        "name": name,
        COL_USER_EMAIL: email,
        COL_USER_PASSWORD: hash_password(password),
        COL_USER_ACTIVE: 1,
        COL_CREATED_AT: datetime.utcnow().isoformat(),
    }

    create_user(user_data)
    return user_data


# -------------------------
# Login
# -------------------------

def login_user(email: str, password: str) -> dict:
    """
    Authenticates user and loads session.
    """
    users = get_by_filter({COL_USER_EMAIL: email, COL_USER_ACTIVE: 1})
    if not users:
        raise ValueError("Invalid credentials")

    user = users[0]

    if not verify_password(password, user[COL_USER_PASSWORD]):
        raise ValueError("Invalid credentials")

    set_user(user[COL_ID])
    
    return user
