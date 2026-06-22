import json

from app.services.openai_service import (
    ask_openai
)


def generate_report(
    contract_type,
    score,
    risks,
    redlines
):

    prompt = f"""
You are a senior legal consultant.

Create a professional executive contract review report.

Contract Type:

{contract_type}

Risk Score:

{score}

Risk Analysis:

{json.dumps(risks, indent=2)}

Redline Recommendations:

{json.dumps(redlines, indent=2)}

Generate:

1. Executive Summary

2. High Risk Areas

3. Medium Risk Areas

4. Missing Clauses

5. Recommended Actions

Return ONLY JSON.

Format:

{{
    "executive_summary": "",
    "high_risk_areas": [],
    "medium_risk_areas": [],
    "missing_clauses": [],
    "recommended_actions": []
}}
"""

    result = ask_openai(
        prompt
    )

    cleaned = (
        result
        .replace("```json", "")
        .replace("```", "")
        .strip()
    )

    return json.loads(
        cleaned
    )