from typing import TypedDict


class ContractState(
    TypedDict,
    total=False
):

    file_path: str

    contract_text: str

    contract_type: str

    clauses: list

    risks: list

    score: dict

    redlines: list

    report: dict

    pdf_file: str