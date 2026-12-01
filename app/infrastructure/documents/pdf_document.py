from io import BytesIO
from pathlib import Path
import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from app.infrastructure.documents.abstract_document import AbstractDocument


class PDFDocument(AbstractDocument):
    extension = "pdf"
    mimetype = "application/pdf"

    def generate(self, products) -> bytes:
        candidates = [
            Path(os.environ.get("PRODUCTS_PDF_FONT", "")),
            Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts/arial.ttf",
            Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
        ]
        font_path = next((path for path in candidates if path.is_file()), None)
        if font_path is None:
            raise RuntimeError("Set PRODUCTS_PDF_FONT to a Cyrillic TrueType font path.")
        if "ProductsFont" not in pdfmetrics.getRegisteredFontNames():
            pdfmetrics.registerFont(TTFont("ProductsFont", str(font_path)))
        output = BytesIO()
        document = SimpleDocTemplate(output, pagesize=landscape(A4), title="Товары")
        table = Table([self.headers, *self.rows(products)], repeatRows=1,
                      colWidths=[35, 230, 155, 130, 110])
        table.setStyle(TableStyle([
            ("FONTNAME", (0, 0), (-1, -1), "ProductsFont"),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e9ecef")),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("TOPPADDING", (0, 0), (-1, -1), 10),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ]))
        document.build([table])
        return output.getvalue()
