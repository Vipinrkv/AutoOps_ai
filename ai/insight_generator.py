# ai/insight_generator.py

from typing import Dict, List

from ai.prompt_templates import business_health_prompt


def generate_insight(metrics: Dict, signals: List) -> Dict:
    """
    Generates human-readable insight from analytics.
    NOTE: AI call is mocked / abstracted.
    """

    prompt = business_health_prompt(metrics, signals)

    # ⚠️ Placeholder for AI call
    # response_text = ai_client.generate(prompt)

    response_text = """
Summary:
Your business is profitable overall but shows cost control issues.

Positives:
- Revenue generation is stable.
- Net profit remains positive.

Risks:
- Expenses exceeded revenue on some days.

Recommendation:
Review daily expense drivers and introduce spending limits.
"""

    return parse_response(response_text)


def parse_response(text: str) -> Dict:
    sections = {
        "summary": "",
        "positives": [],
        "risks": [],
        "recommendation": "",
    }

    current = None
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue

        key = line.lower()
        if key.startswith("summary"):
            current = "summary"
            continue
        if key.startswith("positives"):
            current = "positives"
            continue
        if key.startswith("risks"):
            current = "risks"
            continue
        if key.startswith("recommendation"):
            current = "recommendation"
            continue

        if current == "summary":
            sections["summary"] = line
        elif current in ["positives", "risks"]:
            sections[current].append(line.lstrip("- "))
        elif current == "recommendation":
            sections["recommendation"] = line

    return sections
