from fastapi import (
    FastAPI,
    UploadFile,
    File
)

import shutil

from app.agents.graph import (
    build_graph
)

from app.models.response_model import (
    ReviewResponse
)


app = FastAPI(
    title="ContractIQ API"
)

graph = build_graph()


@app.post(
    "/review-contract",
    response_model=ReviewResponse
)
async def review_contract(

    file: UploadFile = File(...)

):

    upload_path = (
        f"contracts/{file.filename}"
    )

    with open(
        upload_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    result = graph.invoke(

        {
            "file_path":
            upload_path
        }

    )

    return ReviewResponse(

        contract_type=result[
            "contract_type"
        ],

        risk_score=result[
            "score"
        ][
            "overall_risk_score"
        ],

        pdf_file=result[
            "pdf_file"
        ]

    )