"""Data shapes for products."""
from dataclasses import dataclass


@dataclass
class Products:
    id: int
    org_id: int
    sku: object = None
    name: object = None
    weight_g: object = None
    hazmat: object = None
