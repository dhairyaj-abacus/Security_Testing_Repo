"""Data shapes for inventory."""
from dataclasses import dataclass


@dataclass
class Inventory:
    id: int
    org_id: int
    sku: object = None
    location: object = None
    on_hand: object = None
    reserved: object = None
