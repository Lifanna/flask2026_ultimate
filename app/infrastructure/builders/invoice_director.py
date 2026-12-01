from datetime import date
from typing import Iterable

from app.infrastructure.builders.abstract_invoice_builder import AbstractInvoiceBuilder
from app.infrastructure.builders.invoice import Invoice, InvoiceItem


class InvoiceDirector:
    """The same construction algorithm works with any customer builder."""

    def build(self, builder: AbstractInvoiceBuilder, number: str,
              issued_on: date, items: Iterable[InvoiceItem]) -> Invoice:
        builder.reset()
        builder.build_header(number, issued_on)
        builder.build_supplier()
        builder.build_customer()
        builder.build_payment_terms()
        for item in items:
            builder.add_item(item)
        return builder.get_result()
