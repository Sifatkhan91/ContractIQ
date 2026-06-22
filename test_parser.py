from app.agents.parser_agent import (

    extract_text_from_pdf

)

text = extract_text_from_pdf(

    "contracts/test_contract.pdf"

)

print(text[:3000])