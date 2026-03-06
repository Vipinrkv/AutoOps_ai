# ai/prompt_templates.py

def business_health_prompt(metrics: dict, signals: list) -> str:
    """
    Generates a structured prompt for business health insights.
    """

    signals_text = "\n".join(
        f"- [{s['type'].upper()}] {s['message']}"
        for s in signals
    ) if signals else "No significant issues detected."

    return f"""
You are a business operations analyst.

Below are the business performance metrics:
- Total Revenue: {metrics.get('total_revenue')}
- Total Expenses: {metrics.get('total_expenses')}
- Net Profit: {metrics.get('net_profit')}
- Average Daily Revenue: {metrics.get('avg_revenue')}
- Average Daily Expenses: {metrics.get('avg_expenses')}
- Revenue Growth: {metrics.get('revenue_growth')}

Operational signals detected:
{signals_text}

Generate a concise, clear business insight.
Focus on:
- What is going well
- What needs attention
- Avoid numbers repetition
- No assumptions beyond the data
"""
