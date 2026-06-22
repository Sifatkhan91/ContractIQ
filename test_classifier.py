from app.agents.parser_agent import (
    extract_text_from_pdf
)

from app.agents.classifier_agent import (
    classify_contract
)

text = extract_text_from_pdf(
    "contracts/test_contract.pdf"
)

contract_type = classify_contract(
    text
)

print(
    "\nDetected Contract Type:\n"
)

print(
    contract_type
)