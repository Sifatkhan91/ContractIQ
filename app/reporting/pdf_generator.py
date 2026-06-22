from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from reportlab.lib import colors

from reportlab.lib.enums import (
    TA_CENTER
)


def generate_pdf_report(
    contract_type,
    score,
    report,
    output_file="ContractIQ_Report.pdf"
):

    doc = SimpleDocTemplate(
        output_file
    )

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER

    content = []

    # ====================================
    # COVER PAGE
    # ====================================

    content.append(
        Spacer(1, 100)
    )

    content.append(
        Paragraph(
            "ContractIQ",
            title_style
        )
    )

    content.append(
        Paragraph(
            "AI Contract Review Report",
            styles["Heading2"]
        )
    )

    content.append(
        Spacer(1, 40)
    )

    content.append(
        Paragraph(
            f"<b>Contract Type:</b> {contract_type}",
            styles["Normal"]
        )
    )

    content.append(
        Spacer(1, 10)
    )

    risk_color = "green"

    if score >= 70:
        risk_color = "red"

    elif score >= 40:
        risk_color = "orange"

    content.append(
        Paragraph(
            f"""
            <font color="{risk_color}">
            <b>Overall Risk Score: {score}/100</b>
            </font>
            """,
            styles["Heading1"]
        )
    )

    content.append(
        PageBreak()
    )

    # ====================================
    # EXECUTIVE SUMMARY
    # ====================================

    content.append(
        Paragraph(
            "Executive Summary",
            styles["Heading1"]
        )
    )

    content.append(
        Spacer(1, 10)
    )

    content.append(
        Paragraph(
            report["executive_summary"],
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    # ====================================
    # HIGH RISK AREAS
    # ====================================

    content.append(
        Paragraph(
            "High Risk Areas",
            styles["Heading1"]
        )
    )

    content.append(
        Spacer(1, 10)
    )

    for item in report.get(
        "high_risk_areas",
        []
    ):

        if isinstance(
            item,
            dict
        ):

            content.append(
                Paragraph(
                    f"""
                    <b>{item.get('clause_name','')}</b>
                    """,
                    styles["Heading3"]
                )
            )

            content.append(
                Paragraph(
                    item.get(
                        "explanation",
                        ""
                    ),
                    styles["BodyText"]
                )
            )

            content.append(
                Spacer(1, 8)
            )

        else:

            content.append(
                Paragraph(
                    f"• {str(item)}",
                    styles["BodyText"]
                )
            )

    content.append(
        Spacer(1, 20)
    )

    # ====================================
    # MEDIUM RISK AREAS
    # ====================================

    content.append(
        Paragraph(
            "Medium Risk Areas",
            styles["Heading1"]
        )
    )

    content.append(
        Spacer(1, 10)
    )

    for item in report.get(
        "medium_risk_areas",
        []
    ):

        if isinstance(
            item,
            dict
        ):

            content.append(
                Paragraph(
                    f"""
                    <b>{item.get('clause_name','')}</b>
                    """,
                    styles["Heading3"]
                )
            )

            content.append(
                Paragraph(
                    item.get(
                        "explanation",
                        ""
                    ),
                    styles["BodyText"]
                )
            )

            content.append(
                Spacer(1, 8)
            )

        else:

            content.append(
                Paragraph(
                    f"• {str(item)}",
                    styles["BodyText"]
                )
            )

    content.append(
        Spacer(1, 20)
    )

    # ====================================
    # MISSING CLAUSES
    # ====================================

    content.append(
        Paragraph(
            "Missing Clauses",
            styles["Heading1"]
        )
    )

    content.append(
        Spacer(1, 10)
    )

    for item in report.get(
        "missing_clauses",
        []
    ):

        if isinstance(
            item,
            dict
        ):

            content.append(
                Paragraph(
                    f"""
                    • {item.get('clause_name','')}
                    """,
                    styles["BodyText"]
                )
            )

        else:

            content.append(
                Paragraph(
                    f"• {str(item)}",
                    styles["BodyText"]
                )
            )

    content.append(
        Spacer(1, 20)
    )

    # ====================================
    # RECOMMENDED ACTIONS
    # ====================================

    content.append(
        Paragraph(
            "Recommended Actions",
            styles["Heading1"]
        )
    )

    content.append(
        Spacer(1, 10)
    )

    for item in report.get(
        "recommended_actions",
        []
    ):

        if isinstance(
            item,
            dict
        ):

            content.append(
                Paragraph(
                    f"""
                    <b>{item.get('clause_name','')}</b>
                    """,
                    styles["Heading3"]
                )
            )

            content.append(
                Paragraph(
                    item.get(
                        "suggested_revision",
                        ""
                    ),
                    styles["BodyText"]
                )
            )

            content.append(
                Spacer(1, 8)
            )

        else:

            content.append(
                Paragraph(
                    f"• {str(item)}",
                    styles["BodyText"]
                )
            )

    doc.build(
        content
    )

    return output_file