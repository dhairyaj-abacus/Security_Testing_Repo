"""Data shapes for carriers."""
from dataclasses import dataclass


@dataclass
class Carriers:
    id: int
    org_id: int
    name: object = None
    service: object = None
    rate_cents: object = None
    active: object = None
