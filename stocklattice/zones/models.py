"""Data shapes for zones."""
from dataclasses import dataclass


@dataclass
class Zones:
    id: int
    org_id: int
    name: object = None
    parent_id: object = None
    temp_c: object = None
    secured: object = None
