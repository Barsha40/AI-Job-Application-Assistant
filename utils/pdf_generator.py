
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)


def generate_pdf(text, title="AI Job Application Report"):

    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=0.6 * inch,
        leftMargin=0.6 * inch,
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch
    )

    styles = getSampleStyleSheet()

    title_style = styles["Title"]

    body_style = ParagraphStyle(
        "CustomBody",
        parent=styles["BodyText"],
        fontSize=10,
        leading=14,
        spaceAfter=8
    )

    story = []

    story.append(Paragraph(escape(title), title_style))
    story.append(Spacer(1, 20))

    # Convert plain text into PDF paragraphs
    paragraphs = text.split("\n\n")

    for paragraph in paragraphs:

        if paragraph.strip():

            safe_text = escape(paragraph)
            safe_text = safe_text.replace("\n", "<br/>")

            story.append(
                Paragraph(safe_text, body_style)
            )

            story.append(Spacer(1, 8))

    pdf.build(story)

    buffer.seek(0)

    return buffer.getvalue()
