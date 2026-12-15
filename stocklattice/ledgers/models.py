"""Data shapes for ledgers."""
from dataclasses import dataclass


@dataclass
class Ledgers:
    id: int
    org_id: int
    account: object = None
    debit_cents: object = None
    credit_cents: object = None
    posted: object = None
