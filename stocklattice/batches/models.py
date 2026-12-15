"""Data shapes for batches."""
from dataclasses import dataclass


@dataclass
class Batches:
    id: int
    org_id: int
    sku: object = None
    lot: object = None
    expiry: object = None
    qty: object = None
