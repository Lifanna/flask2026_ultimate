from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class InvoiceItem:
    name: str
    price: Decimal
    quantity: int

    def __post_init__(self):
        if not self.price.is_finite() or self.price < 0:
            raise ValueError("Price must be finite and nonnegative")
        if type(self.quantity) is not int or self.quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

    @property
    def total(self) -> Decimal:
        return (self.price * self.quantity).quantize(Decimal("0.01"))


@dataclass(frozen=True)
class Invoice:
    number: str
    issued_on: date
    supplier: str
    customer: str
    customer_bin: str
    customer_address: str
    payment_terms: str
    items: tuple[InvoiceItem, ...]
    currency: str = "KZT"

    @property
    def total(self) -> Decimal:
        return sum((item.total for item in self.items), Decimal("0.00"))
