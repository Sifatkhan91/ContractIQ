import pdfplumber


def extract_text_from_pdf(
    file_path
):

    try:

        text = ""

        with pdfplumber.open(
            file_path
        ) as pdf:

            for page in pdf.pages:

                page_text = (
                    page.extract_text()
                )

                if page_text:

                    text += page_text
                    text += "\n"

        return text.strip()

    except Exception as e:

        raise Exception(
            f"PDF Parsing Error: {str(e)}"
        )