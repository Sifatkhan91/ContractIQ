from pydantic import (
    BaseModel
)


class ReviewResponse(
    BaseModel
):

    contract_type: str

    risk_score: int

    pdf_file: str