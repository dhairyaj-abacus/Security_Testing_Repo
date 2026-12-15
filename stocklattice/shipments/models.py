"""Data shapes for shipments."""
from dataclasses import dataclass


@dataclass
class Shipments:
    id: int
    org_id: int
    tracking: object = None
    carrier: object = None
    weight_g: object = None
    delivered: object = None
