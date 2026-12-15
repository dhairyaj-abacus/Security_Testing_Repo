"""Data shapes for suppliers."""
from dataclasses import dataclass


@dataclass
class Suppliers:
    id: int
    org_id: int
    name: object = None
    terms: object = None
    rating: object = None
    preferred: object = None
