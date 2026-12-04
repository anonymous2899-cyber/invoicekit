import pytest

from invoicekit.totals import LineItem, format_money, invoice_total, subtotal

ITEMS = [LineItem("Design", 2, 150.0), LineItem("Hosting", 1, 49.99)]


def test_subtotal():
    assert subtotal(ITEMS) == 349.99


@pytest.mark.parametrize(
    "tax, discount, expected",
    [
        (0.0, 0.0, 349.99),
        (0.05, 0.0, 367.49),
        (0.05, 49.99, 315.0),
    ],
)
def test_invoice_total(tax, discount, expected):
    assert invoice_total(ITEMS, tax_rate=tax, discount=discount) == expected


def test_negative_values_rejected():
    with pytest.raises(ValueError):
        invoice_total(ITEMS, tax_rate=-0.1)


@pytest.mark.parametrize(
    "amount, currency, expected",
    [
        (1234.5, "$", "$1,234.50"),
        (0, "€", "€0.00"),
        (99.999, "$", "$100.00")
    ],
)
def test_format_money(amount, currency, expected):
    assert format_money(amount, currency) == expected

def test_discount_larger_than_subtotal_gives_zero():
    assert invoice_total([LineItem("Tea", 1, 10.0)], discount=25.0) == 0.0
