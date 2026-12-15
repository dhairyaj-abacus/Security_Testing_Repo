"""Data shapes for invoices."""
from dataclasses import dataclass


@dataclass
class Invoices:
    id: int
    org_id: int
    number: object = None
    amount_cents: object = None
    due: object = None
    settled: object = None
