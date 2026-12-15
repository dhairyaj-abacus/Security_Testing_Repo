"""Data shapes for orders."""
from dataclasses import dataclass


@dataclass
class Orders:
    id: int
    org_id: int
    number: object = None
    total_cents: object = None
    placed: object = None
    fulfilled: object = None
