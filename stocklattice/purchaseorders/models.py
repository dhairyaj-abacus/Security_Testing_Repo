"""Data shapes for purchaseorders."""
from dataclasses import dataclass


@dataclass
class Purchaseorders:
    id: int
    org_id: int
    number: object = None
    supplier_id: object = None
    total_cents: object = None
    received: object = None
