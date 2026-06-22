from app.agents.parser_agent import (
    extract_text_from_pdf
)

from app.agents.clause_agent import (
    extract_clauses
)

from app.agents.risk_agent import (
    analyze_risks
)

from app.agents.redline_agent import (
    generate_redlines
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

redlines = generate_redlines(
    risks
)

for item in redlines:

    print(
        "\n===================================="
    )

    print(
        item["clause_name"]
    )

    print(
        "\nIssue:"
    )

    print(
        item["issue"]
    )

    print(
        "\nSuggested Revision:"
    )

    print(
        item["suggested_revision"]
    )

    print(
        "\nReason:"
    )

    print(
        item["reason"]
    )