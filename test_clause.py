from app.agents.parser_agent import (
    extract_text_from_pdf
)

from app.agents.clause_agent import (
    extract_clauses
)

text = extract_text_from_pdf(
    "contracts/test_contract.pdf"
)

clauses = extract_clauses(
    text
)

for clause in clauses:

    print(
        "\n================"
    )

    print(
        clause["clause_name"]
    )

    print(
        "----------------"
    )

    print(
        clause["clause_text"][:500]
    )