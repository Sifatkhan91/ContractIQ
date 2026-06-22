import json

from app.services.openai_service import (
    ask_openai
)


def analyze_risks(
    clauses
):

    prompt = f"""
You are a senior legal risk analyst.

Analyze the following contract clauses.

For each clause provide:

- clause_name
- risk_level (Low, Medium, High)
- evidence
- explanation

IMPORTANT:

The evidence must be copied from the clause text.

Return ONLY valid JSON.

Format:

[
    {{
        "clause_name": "",
        "risk_level": "",
        "evidence": "",
        "explanation": ""
    }}
]

Clauses:

{json.dumps(clauses, indent=2)}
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