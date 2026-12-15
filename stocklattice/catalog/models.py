"""Data shapes for catalog."""
from dataclasses import dataclass


@dataclass
class Catalog:
    id: int
    org_id: int
    sku: object = None
    title: object = None
    price_cents: object = None
    taxable: object = None
