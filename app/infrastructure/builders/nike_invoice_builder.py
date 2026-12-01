from app.infrastructure.builders.abstract_invoice_builder import AbstractInvoiceBuilder


class NikeInvoiceBuilder(AbstractInvoiceBuilder):
    def build_customer(self):
        self._fields.update(customer="ТОО Nike", customer_bin="000000000001",
                            customer_address="Алматы, Демонстрационная улица, 1")
        return self

    def build_payment_terms(self):
        self._fields["payment_terms"] = "Демо: предоплата 100%"
        return self
