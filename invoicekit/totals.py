"""Invoice total calculations."""

from dataclasses import dataclass


@dataclass(frozen=True)
class LineItem:
    description: str
    quantity: int
    unit_price: float


def subtotal(items: list[LineItem]) -> float:
    return round(sum(item.quantity * item.unit_price for item in items), 2)


def invoice_total(items: list[LineItem], tax_rate: float = 0.0, discount: float = 0.0) -> float:
    """Subtotal, minus a flat discount, plus tax on what is left."""
    if tax_rate < 0 or discount < 0:
        raise ValueError("tax rate and discount cannot be negative")
    taxable = max(subtotal(items) - discount, 0.0)
    return round(taxable * (1 + tax_rate), 2)

def format_money(amount: float, currency: str = "$") -> str:
    """Format an amount"""
    return f"{currency}{amount:,.2f}"
