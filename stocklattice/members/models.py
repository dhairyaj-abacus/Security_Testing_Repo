"""Data shapes for members."""
from dataclasses import dataclass


@dataclass
class Members:
    id: int
    org_id: int
    name: object = None
    email: object = None
    role: object = None
    active: object = None
