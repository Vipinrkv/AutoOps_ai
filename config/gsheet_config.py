# config/gsheet_config.py

# -------------------------
# Spreadsheet
# -------------------------

SPREADSHEET_NAME = "AUTOOPS_AI_DB"


# -------------------------
# Sheet / Tab Names
# -------------------------

USERS_SHEET = "users_master"
BUSINESSES_SHEET = "businesses_master"
DAILY_LOGS_SHEET = "daily_logs"
INSIGHTS_SHEET = "insights"


# -------------------------
# Common Column Names
# -------------------------

COL_ID = "id"
COL_CREATED_AT = "created_at"
COL_UPDATED_AT = "updated_at"


# -------------------------
# User Columns
# -------------------------

COL_USER_NAME = "name"
COL_USER_EMAIL = "email"
COL_USER_PASSWORD = "password_hash"
COL_USER_ACTIVE = "is_active"


# -------------------------
# Business Columns
# -------------------------

COL_BUSINESS_NAME = "business_name"
COL_BUSINESS_OWNER_ID = "owner_user_id"


# 🔹 REQUIRED ALIASES (used in services, mapped to real columns)
COL_USER_ID = COL_BUSINESS_OWNER_ID   # owner_user_id
COL_ACTIVE = COL_USER_ACTIVE          # is_active


# -------------------------
# Daily Log Columns
# -------------------------

COL_LOG_DATE = "log_date"
COL_LOG_REVENUE = "revenue"
COL_LOG_EXPENSE = "expense"
COL_LOG_NOTES = "notes"


# -------------------------
# Foreign Keys
# -------------------------

COL_BUSINESS_ID = "business_id"
