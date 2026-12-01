from app.infrastructure.builders.abstract_invoice_builder import AbstractInvoiceBuilder


class AdidasInvoiceBuilder(AbstractInvoiceBuilder):
    def build_customer(self):
        self._fields.update(customer="ТОО Адидас", customer_bin="000000000003",
                            customer_address="Шымкент, Демонстрационная улица, 3")
        return self

    def build_payment_terms(self):
        self._fields["payment_terms"] = "Демо: оплата в течение 10 дней"
        return self
