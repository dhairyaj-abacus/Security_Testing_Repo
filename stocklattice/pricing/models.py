"""Data shapes for pricing."""
from dataclasses import dataclass


@dataclass
class Pricing:
    id: int
    org_id: int
    sku: object = None
    list_cents: object = None
    floor_cents: object = None
    currency: object = None
