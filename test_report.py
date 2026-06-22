from app.agents.parser_agent import (
    extract_text_from_pdf
)

from app.agents.classifier_agent import (
    classify_contract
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

from app.agents.redline_agent import (
    generate_redlines
)

from app.agents.report_agent import (
    generate_report
)


text = extract_text_from_pdf(
    "contracts/test_contract.pdf"
)

contract_type = classify_contract(
    text
)

clauses = extract_clauses(
    text
)

risks = analyze_risks(
    clauses
)

score = score_contract(
    risks
)

redlines = generate_redlines(
    risks
)

report = generate_report(

    contract_type,

    score["overall_risk_score"],

    risks,

    redlines

)

print(
    "\n===================================="
)

print(
    "CONTRACT REVIEW REPORT"
)

print(
    "===================================="
)

print(
    "\nContract Type:"
)

print(
    contract_type
)

print(
    "\nOverall Risk Score:"
)

print(
    score["overall_risk_score"]
)

print(
    "\nExecutive Summary:"
)

print(
    report["executive_summary"]
)

print(
    "\nHigh Risk Areas:"
)

for item in report[
    "high_risk_areas"
]:

    print(
        "-",
        item
    )

print(
    "\nMedium Risk Areas:"
)

for item in report[
    "medium_risk_areas"
]:

    print(
        "-",
        item
    )

print(
    "\nMissing Clauses:"
)

for item in report[
    "missing_clauses"
]:

    print(
        "-",
        item
    )

print(
    "\nRecommended Actions:"
)

for item in report[
    "recommended_actions"
]:

    print(
        "-",
        item
    )