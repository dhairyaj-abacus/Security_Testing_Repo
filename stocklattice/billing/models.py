"""Data shapes for billing."""
from dataclasses import dataclass


@dataclass
class Billing:
    id: int
    org_id: int
    plan: object = None
    amount_cents: object = None
    period: object = None
    paid: object = None
