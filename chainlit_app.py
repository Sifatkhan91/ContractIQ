import chainlit as cl

import requests

import os


API_URL = (
    "http://127.0.0.1:8000/review-contract"
)


@cl.on_chat_start
async def start():

    await cl.Message(
        content="""
# ContractIQ

Upload a contract PDF and I will:

✅ Classify the contract

✅ Analyze legal risks

✅ Generate recommendations

✅ Create a PDF report
"""
    ).send()


@cl.on_message
async def main(message: cl.Message):

    files = message.elements

    if not files:

        await cl.Message(
            content="Please uplsoad a PDF contract."
        ).send()

        return

    uploaded_file = files[0]

    await cl.Message(
        content="Analyzing contract..."
    ).send()

    with open(
        uploaded_file.path,
        "rb"
    ) as f:

        response = requests.post(

            API_URL,

            files={
                "file": (
                    os.path.basename(
                        uploaded_file.path
                    ),
                    f,
                    "application/pdf"
                )
            }

        )

    result = response.json()

    summary = f"""
## Contract Analysis Complete

**Contract Type**
{result['contract_type']}

**Risk Score**
{result['risk_score']}/100

**PDF Report**
{result['pdf_file']}
"""

    await cl.Message(
        content=summary
    ).send()