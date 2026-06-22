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

from app.reporting.pdf_generator import (
    generate_pdf_report
)


def parser_node(state):

    text = extract_text_from_pdf(
        state["file_path"]
    )

    state["contract_text"] = text

    return state


def classifier_node(state):

    contract_type = classify_contract(
        state["contract_text"]
    )

    state["contract_type"] = contract_type

    return state


def clause_node(state):

    clauses = extract_clauses(
        state["contract_text"]
    )

    state["clauses"] = clauses

    return state


def risk_node(state):

    risks = analyze_risks(
        state["clauses"]
    )

    state["risks"] = risks

    return state


def score_node(state):

    score = score_contract(
        state["risks"]
    )

    state["score"] = score

    return state


def redline_node(state):

    redlines = generate_redlines(
        state["risks"]
    )

    state["redlines"] = redlines

    return state


def report_node(state):

    report = generate_report(
        state["contract_type"],
        state["score"]["overall_risk_score"],
        state["risks"],
        state["redlines"]
    )

    state["report"] = report

    return state


def pdf_node(state):

    pdf_file = generate_pdf_report(
        state["contract_type"],
        state["score"]["overall_risk_score"],
        state["report"]
    )

    state["pdf_file"] = pdf_file

    return state