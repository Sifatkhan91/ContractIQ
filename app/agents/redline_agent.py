import json

from app.services.openai_service import (
    ask_openai
)


def generate_redlines(
    risks
):

    prompt = f"""
You are a senior contract lawyer.

For each risky clause:

1. Identify the issue.
2. Suggest improved contract language.
3. Explain why.

Return ONLY JSON.

Format:

[
    {{
        "clause_name": "",
        "issue": "",
        "suggested_revision": "",
        "reason": ""
    }}
]

Risk Analysis:

{json.dumps(risks, indent=2)}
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