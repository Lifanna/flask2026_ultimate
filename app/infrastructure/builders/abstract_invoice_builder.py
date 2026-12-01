from abc import ABC, abstractmethod
from datetime import date

from app.infrastructure.builders.invoice import Invoice, InvoiceItem


class AbstractInvoiceBuilder(ABC):
    """Build an invoice in steps; customer details belong to concrete builders."""

    def __init__(self):
        self.reset()

    def reset(self):
        self._fields = {}
        self._items = []
        return self

    def build_header(self, number: str, issued_on: date):
        self._fields.update(number=number, issued_on=issued_on)
        return self

    def build_supplier(self):
        self._fields["supplier"] = "ТОО 3D Print Store (демо)"
        return self

    @abstractmethod
    def build_customer(self):
        pass

    @abstractmethod
    def build_payment_terms(self):
        pass

    def add_item(self, item: InvoiceItem):
        self._items.append(item)
        return self

    def get_result(self) -> Invoice:
        required = {"number", "issued_on", "supplier", "customer",
                    "customer_bin", "customer_address", "payment_terms"}
        if not required.issubset(self._fields) or not self._items:
            raise ValueError("Complete every invoice step and add at least one item")
        return Invoice(**self._fields, items=tuple(self._items))
