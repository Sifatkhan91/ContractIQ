from app.services.openai_service import (
    ask_openai
)

import json


def score_contract(
    risks
):

    prompt = f"""
You are a senior legal risk analyst.

Based on these clause risks:

{json.dumps(risks, indent=2)}

Calculate:

1. Overall risk score (0-100)

2. Executive summary

Return ONLY JSON.

Format:

{{
    "overall_risk_score": 0,
    "executive_summary": ""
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