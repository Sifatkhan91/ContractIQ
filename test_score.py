from app.agents.parser_agent import (
    extract_text_from_pdf
)

from app.agents.clause_agent import (
    extract_clauses
)

from app.agents.risk_agent import (
    analyze_risks
)

from app.agents.scoring_agent import (
    score_contract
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

result = score_contract(
    risks
)

print(
    "\nOverall Risk Score:"
)

print(
    result[
        "overall_risk_score"
    ]
)

print(
    "\nExecutive Summary:\n"
)

print(
    result[
        "executive_summary"
    ]
)