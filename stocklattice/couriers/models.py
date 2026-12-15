"""Data shapes for couriers."""
from dataclasses import dataclass


@dataclass
class Couriers:
    id: int
    org_id: int
    name: object = None
    phone: object = None
    zone: object = None
    on_shift: object = None
