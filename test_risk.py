from app.agents.parser_agent import (
    extract_text_from_pdf
)

from app.agents.clause_agent import (
    extract_clauses
)

from app.agents.risk_agent import (
    analyze_risks
)

text = extract_text_from_pdf(
    "contracts/test_contract.pdf"
)

clauses = extract_clauses(
    text
)

risks = analyze_risks(
    clauses
)

for risk in risks:

    print(
        "\n================================"
    )

    print(
        risk["clause_name"]
    )

    print(
        "--------------------------------"
    )

    print(
        "Risk:",
        risk["risk_level"]
    )

    print(
        "\nEvidence:"
    )

    print(
        risk["evidence"]
    )

    print(
        "\nExplanation:"
    )

    print(
        risk["explanation"]
    )