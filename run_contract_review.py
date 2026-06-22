from app.agents.graph import (
    build_graph
)

graph = build_graph()

result = graph.invoke(

    {
        "file_path":
        "contracts/test_contract.pdf"
    }

)

print(
    "\nReview Complete\n"
)

print(
    "Contract Type:",
    result["contract_type"]
)

print(
    "Risk Score:",
    result["score"][
        "overall_risk_score"
    ]
)

print(
    "PDF:",
    result["pdf_file"]
)