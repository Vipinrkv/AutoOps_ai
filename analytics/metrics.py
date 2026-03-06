# analytics/metrics.py

from typing import List, Dict


def calculate_totals(logs):
    revenue = sum(l.get("revenue", 0) for l in logs)
    expense = sum(l.get("expense", 0) for l in logs)

    return {
        "total_revenue": revenue,
        "total_expenses": expense,
        "net_profit": revenue - expense,
    }



def calculate_daily_average(logs: List[Dict]) -> Dict:
    """
    Calculates daily averages.
    """
    if not logs:
        return {
            "avg_revenue": 0,
            "avg_expenses": 0,
        }

    totals = calculate_totals(logs)
    days = len(logs)

    return {
        "avg_revenue": totals["total_revenue"] / days,
        "avg_expenses": totals["total_expenses"] / days,
    }


def calculate_growth(logs):
    if len(logs) < 2:
        return {"revenue_growth": 0}

    logs = sorted(logs, key=lambda x: x["log_date"])

    first = logs[0].get("revenue", 0)
    last = logs[-1].get("revenue", 0)

    return {"revenue_growth": last - first}
