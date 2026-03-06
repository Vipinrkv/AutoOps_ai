# data/businesses_repo.py

from data.sheet_client import get_worksheet
from config.gsheet_config import BUSINESSES_SHEET, COL_ID
from data.sheet_client import append_row_by_headers

def create(data: dict):
    ws = get_worksheet(BUSINESSES_SHEET)
    append_row_by_headers(ws, data)
    return data


def get_by_id(business_id: str):
    ws = get_worksheet(BUSINESSES_SHEET)
    records = ws.get_all_records()

    for row in records:
        if row.get(COL_ID) == business_id:
            return row
    return None


def get_by_filter(filters: dict):
    ws = get_worksheet(BUSINESSES_SHEET)
    
    try:
        records = ws.get_all_records()
    except IndexError:
        # Sheet has headers but no valid data rows yet
        return []

    return [
        row for row in records
        if all(row.get(k) == v for k, v in filters.items())
    ]


def update(business_id: str, updates: dict):
    from datetime import datetime
    updates["updated_at"] = datetime.utcnow().isoformat()

    ws = get_worksheet(BUSINESSES_SHEET)
    records = ws.get_all_records()

    for index, row in enumerate(records, start=2):
        if row.get(COL_ID) == business_id:
            for key, value in updates.items():
                col_index = list(row.keys()).index(key) + 1
                ws.update_cell(index, col_index, value)
            return True

    return False
