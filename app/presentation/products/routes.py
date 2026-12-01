from io import BytesIO
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from flask import Blueprint, abort, render_template, request, send_file
from app.infrastructure.exporters.excel_exporter import ExcelExporter
from app.infrastructure.exporters.html_exporter import HTMLExporter
from app.infrastructure.exporters.pdf_exporter import PDFExporter
from app.infrastructure.builders.adidas_invoice_builder import AdidasInvoiceBuilder
from app.infrastructure.builders.aibek_invoice_builder import AibekInvoiceBuilder
from app.infrastructure.builders.nike_invoice_builder import NikeInvoiceBuilder
from app.infrastructure.builders.invoice import InvoiceItem
from app.infrastructure.builders.invoice_director import InvoiceDirector
import logging


products_bp = Blueprint("products", __name__, url_prefix="/products")

# Shared mock data for the page and every export format.
PRODUCTS = (
    {"id": 1, "name": "Creality Ender 3", "category": "3D-принтеры", "price": 125000, "quantity": 8},
    {"id": 2, "name": "Bambu Lab A1", "category": "3D-принтеры", "price": 245000, "quantity": 5},
    {"id": 3, "name": "PLA пластик, 1 кг", "category": "Материалы", "price": 7500, "quantity": 30},
    {"id": 4, "name": "PETG пластик, 1 кг", "category": "Материалы", "price": 9000, "quantity": 24},
    {"id": 5, "name": "Сопло 0.4 мм", "category": "Аксессуары", "price": 1500, "quantity": 50},
)
EXPORTERS = {"excel": ExcelExporter, "pdf": PDFExporter, "html": HTMLExporter}

INVOICE_BUILDERS = {
    "nike": ("ТОО Nike", NikeInvoiceBuilder),
    "aibek": ("ТОО Айбек", AibekInvoiceBuilder),
    "adidas": ("ТОО Адидас", AdidasInvoiceBuilder),
}

# Order quantities are separate from the warehouse stock quantities in PRODUCTS.
MOCK_ORDER = ((PRODUCTS[0], 1), (PRODUCTS[2], 2), (PRODUCTS[4], 3))


@products_bp.route("/invoices/", methods=["GET", "POST"])
def invoices():
    invoice = None
    selected = request.form.get("customer", "nike")
    if request.method == "POST":
        customer = INVOICE_BUILDERS.get(selected)
        if customer is None:
            abort(400, description="Неизвестный заказчик.")
        items = [InvoiceItem(product["name"], Decimal(str(product["price"])), quantity)
                 for product, quantity in MOCK_ORDER]
        invoice = InvoiceDirector().build(
            customer[1](), number=f"DEMO-{selected.upper()}-001",
            issued_on=datetime.now(timezone(timedelta(hours=5))).date(), items=items,
        )
    return render_template("products/invoices.html", invoice=invoice,
                           customers=INVOICE_BUILDERS, selected=selected,
                           mock_order=MOCK_ORDER)


@products_bp.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_template("products/index.html", products=PRODUCTS)
    exporter_class = EXPORTERS.get(request.form.get("format"))
    if exporter_class is None:
        abort(400, description="Выберите формат экспорта: excel, pdf или html.")
    exporter = exporter_class()
    content = exporter.process(PRODUCTS)
    document = exporter.create_document()

    logger = Logger()

    return send_file(BytesIO(content), mimetype=document.mimetype,
                     as_attachment=True, download_name=f"products.{document.extension}")
