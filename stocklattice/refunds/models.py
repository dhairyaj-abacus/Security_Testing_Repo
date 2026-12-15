"""Data shapes for refunds."""
from dataclasses import dataclass


@dataclass
class Refunds:
    id: int
    org_id: int
    payment_id: object = None
    amount_cents: object = None
    reason: object = None
    issued: object = None
