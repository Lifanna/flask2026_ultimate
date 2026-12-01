from app.infrastructure.builders.abstract_invoice_builder import AbstractInvoiceBuilder


class AibekInvoiceBuilder(AbstractInvoiceBuilder):
    def build_customer(self):
        self._fields.update(customer="ТОО Айбек", customer_bin="000000000002",
                            customer_address="Астана, Демонстрационная улица, 2")
        return self

    def build_payment_terms(self):
        self._fields["payment_terms"] = "Демо: оплата в течение 5 дней"
        return self
