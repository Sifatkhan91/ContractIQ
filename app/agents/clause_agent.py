import json

from app.services.openai_service import (
    ask_openai
)


def extract_clauses(
    contract_text
):

    prompt = f"""
You are a legal contract analyst.

Extract important clauses from the contract.

Return ONLY valid JSON.

Do not use markdown.

Do not use ```json.

Format:

[
    {{
        "clause_name": "",
        "clause_text": ""
    }}
]

Important clauses:

- Confidentiality
- Liability
- Indemnification
- Termination
- Payment Terms
- Intellectual Property
- Non-Compete
- Governing Law

Contract:

{contract_text[:8000]}
"""

    result = ask_openai(
        prompt
    )

    cleaned_result = (
        result
        .replace("```json", "")
        .replace("```", "")
        .strip()
    )

    return json.loads(
        cleaned_result
    )