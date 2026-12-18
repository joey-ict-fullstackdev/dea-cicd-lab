"""Pricing helpers used by notebooks/orders_report.py."""

TAX_RATE = 0.10


def add_tax(amount: float) -> float:
    """Return the amount with tax added, rounded to cents."""
    return round(amount * (1 + TAX_RATE), 2)
