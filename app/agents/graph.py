from langgraph.graph import (
    StateGraph,
    END
)

from app.agents.state import (
    ContractState
)

from app.agents.nodes import (
    parser_node,
    classifier_node,
    clause_node,
    risk_node,
    score_node,
    redline_node,
    report_node,
    pdf_node
)


def build_graph():

    workflow = StateGraph(
        ContractState
    )

    workflow.add_node(
        "parser",
        parser_node
    )

    workflow.add_node(
        "classifier",
        classifier_node
    )

    workflow.add_node(
        "clause",
        clause_node
    )

    workflow.add_node(
        "risk",
        risk_node
    )

    workflow.add_node(
        "score",
        score_node
    )

    workflow.add_node(
        "redline",
        redline_node
    )

    workflow.add_node(
        "report",
        report_node
    )

    workflow.add_node(
        "pdf",
        pdf_node
    )

    workflow.set_entry_point(
        "parser"
    )

    workflow.add_edge(
        "parser",
        "classifier"
    )

    workflow.add_edge(
        "classifier",
        "clause"
    )

    workflow.add_edge(
        "clause",
        "risk"
    )

    workflow.add_edge(
        "risk",
        "score"
    )

    workflow.add_edge(
        "score",
        "redline"
    )

    workflow.add_edge(
        "redline",
        "report"
    )

    workflow.add_edge(
        "report",
        "pdf"
    )

    workflow.add_edge(
        "pdf",
        END
    )

    return workflow.compile()