"""Data shapes for payments."""
from dataclasses import dataclass


@dataclass
class Payments:
    id: int
    org_id: int
    method: object = None
    amount_cents: object = None
    captured: object = None
    refunded: object = None
