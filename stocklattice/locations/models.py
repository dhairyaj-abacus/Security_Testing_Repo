"""Data shapes for locations."""
from dataclasses import dataclass


@dataclass
class Locations:
    id: int
    org_id: int
    code: object = None
    kind: object = None
    region: object = None
    capacity: object = None
