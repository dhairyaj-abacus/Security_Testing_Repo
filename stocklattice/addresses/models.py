"""Data shapes for addresses."""
from dataclasses import dataclass


@dataclass
class Addresses:
    id: int
    org_id: int
    line1: object = None
    city: object = None
    country: object = None
    postcode: object = None
