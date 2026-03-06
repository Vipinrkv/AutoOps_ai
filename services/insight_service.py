# services/insight_service.py
import uuid
from datetime import datetime
from data.insights_repo import create, get_by_filter
from services.daily_log_service import get_daily_logs
from analytics.metrics import calculate_totals, calculate_daily_average, calculate_growth
from analytics.rules import run_all_rules
from ai.insight_generator import generate_insight
from core.session import get_business
from utils.date_utils import today_iso

def generate_business_insight():
    business_id = get_business()
    if not business_id:
        raise ValueError("No active business")

    today = today_iso()

    existing = get_by_filter({
        "business_id": business_id,
        "log_date": today,
    })

    if existing:
        return generate_insight(
            metrics={},  # reuse latest logic if needed
            signals=[]
        )

    logs = get_daily_logs()

    metrics = {}
    metrics.update(calculate_totals(logs))
    metrics.update(calculate_daily_average(logs))
    metrics.update(calculate_growth(logs))

    signals = run_all_rules(logs)
    insight = generate_insight(metrics, signals)

    record = {
        "id": f"ins_{uuid.uuid4()}",
        "business_id": business_id,
        "log_date": datetime.utcnow().date().isoformat(),
        "insight_text": insight["summary"] + "\n\n" + insight["recommendation"],
        "created_at": datetime.utcnow().isoformat(),
    }

    create(record)
    return insight


def get_latest_insight():
    business_id = get_business()
    records = get_by_filter({"business_id": business_id})
    if not records:
        return None

    records.sort(key=lambda x: x["created_at"], reverse=True)
    return records[0]
