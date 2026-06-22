from app.services.openai_service import (
    ask_openai
)


def classify_contract(
    contract_text
):

    prompt = f"""
You are a legal contract expert.

Determine the contract type.

Possible contract types:

- NDA
- Employment Agreement
- Vendor Agreement
- Service Agreement
- Professional Services Agreement
- Partnership Agreement
- Lease Agreement
- Other

Contract:

{contract_text[:6000]}

Return ONLY the contract type.
"""

    result = ask_openai(
        prompt
    )

    return result.strip()