# analytics/rules.py

from typing import List, Dict


def detect_expense_spikes(logs: List[Dict]) -> List[Dict]:
    signals = []

    for log in logs:
        revenue = log.get("revenue", 0)
        expense = log.get("expense", 0)

        if expense > revenue:
            signals.append({
                "type": "warning",
                "code": "EXPENSE_GT_REVENUE",
                "date": log.get("log_date"),
                "message": "Expenses exceeded revenue",
            })

    return signals


def detect_missing_logs(logs: List[Dict], expected_days: int) -> List[Dict]:
    """
    Detects missing operational days.
    """
    actual_days = len(logs)

    if actual_days >= expected_days:
        return []

    return [{
        "type": "info",
        "code": "MISSING_LOGS",
        "message": f"{expected_days - actual_days} operational days missing"
    }]


def run_all_rules(logs: List[Dict], expected_days: int = 30) -> List[Dict]:
    signals = []
    signals.extend(detect_expense_spikes(logs))
    signals.extend(detect_missing_logs(logs, expected_days))
    return signals

