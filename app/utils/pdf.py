from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.graphics.shapes import Drawing, Rect, String
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from app.models.quote import Quote


def _build_logo() -> Drawing:
    drawing = Drawing(320, 90)
    drawing.add(Rect(0, 0, 320, 90, rx=16, ry=16, fillColor=colors.HexColor("#0F172A"), strokeColor=colors.HexColor("#0F172A")))
    drawing.add(Rect(18, 16, 58, 58, rx=14, ry=14, fillColor=colors.HexColor("#0EA5E9"), strokeColor=colors.HexColor("#0EA5E9")))
    drawing.add(String(34, 35, "P", fontName="Helvetica-Bold", fontSize=30, fillColor=colors.white))
    drawing.add(String(96, 52, "Backend Codex", fontName="Helvetica-Bold", fontSize=22, fillColor=colors.white))
    drawing.add(String(96, 31, "Servicios corporativos para cotizaciones", fontName="Helvetica", fontSize=11, fillColor=colors.HexColor("#CBD5E1")))
    return drawing


def build_quote_pdf(quote: Quote) -> bytes:
    buffer = BytesIO()
    document = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=18 * mm, leftMargin=18 * mm, topMargin=16 * mm)
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle("Title", parent=styles["Heading1"], textColor=colors.HexColor("#0F172A"))
    body_style = ParagraphStyle("Body", parent=styles["BodyText"], leading=15)
    story = []

    story.append(_build_logo())
    story.append(Spacer(1, 8))

    story.append(Paragraph(f"Cotizacion {quote.folio}", title_style))
    story.append(Spacer(1, 8))
    story.append(Paragraph(f"Cliente: {quote.customer_name}<br/>Correo: {quote.customer_email}<br/>Estado: {quote.status}", body_style))
    story.append(Spacer(1, 10))

    data = [["Producto", "Cantidad", "Precio unitario", "Subtotal"]]
    for item in quote.items:
        data.append(
            [
                item.product_name,
                str(item.quantity),
                f"${item.unit_price:.2f}",
                f"${item.subtotal:.2f}",
            ]
        )
    data.append(["", "", "Total", f"${quote.total:.2f}"])

    table = Table(data, colWidths=[80 * mm, 25 * mm, 35 * mm, 35 * mm])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("BACKGROUND", (0, 1), (-1, -2), colors.HexColor("#F8FAFC")),
                ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#E2E8F0")),
            ]
        )
    )
    story.append(table)

    if quote.notes:
        story.append(Spacer(1, 10))
        story.append(Paragraph(f"Notas: {quote.notes}", body_style))

    document.build(story)
    return buffer.getvalue()
