"""Data shapes for warehouses."""
from dataclasses import dataclass


@dataclass
class Warehouses:
    id: int
    org_id: int
    code: object = None
    region: object = None
    sqft: object = None
    automated: object = None
