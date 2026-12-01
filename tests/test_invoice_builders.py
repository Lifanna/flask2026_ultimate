import unittest
from datetime import date
from decimal import Decimal

from app.infrastructure.builders.adidas_invoice_builder import AdidasInvoiceBuilder
from app.infrastructure.builders.aibek_invoice_builder import AibekInvoiceBuilder
from app.infrastructure.builders.nike_invoice_builder import NikeInvoiceBuilder
from app.infrastructure.builders.invoice import InvoiceItem
from app.infrastructure.builders.invoice_director import InvoiceDirector


class InvoiceBuilderTests(unittest.TestCase):
    def test_all_customers_and_exact_totals(self):
        for builder_class, name in (
            (NikeInvoiceBuilder, "ТОО Nike"),
            (AibekInvoiceBuilder, "ТОО Айбек"),
            (AdidasInvoiceBuilder, "ТОО Адидас"),
        ):
            with self.subTest(customer=name):
                invoice = InvoiceDirector().build(
                    builder_class(), "DEMO-001", date(2026, 11, 10),
                    [InvoiceItem("Товар", Decimal("0.10"), 3)],
                )
                self.assertEqual(invoice.customer, name)
                self.assertEqual(invoice.total, Decimal("0.30"))
                self.assertTrue(invoice.payment_terms)

    def test_reusing_builder_preserves_previous_invoice(self):
        builder = NikeInvoiceBuilder()
        director = InvoiceDirector()
        first = director.build(builder, "1", date.today(),
                               [InvoiceItem("First", Decimal("10"), 2)])
        second = director.build(builder, "2", date.today(),
                                [InvoiceItem("Second", Decimal("5"), 1)])
        self.assertEqual(first.total, Decimal("20"))
        self.assertEqual(second.total, Decimal("5"))
        self.assertEqual(len(second.items), 1)

    def test_incomplete_invoice_is_rejected(self):
        with self.assertRaises(ValueError):
            NikeInvoiceBuilder().get_result()

    def test_invalid_items_are_rejected(self):
        for price, quantity in (("-1", 1), ("NaN", 1), ("1", 0), ("1", 1.5)):
            with self.subTest(price=price, quantity=quantity):
                with self.assertRaises(ValueError):
                    InvoiceItem("Item", Decimal(price), quantity)


if __name__ == "__main__":
    unittest.main()
