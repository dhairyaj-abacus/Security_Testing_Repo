"""Data shapes for adjustments."""
from dataclasses import dataclass


@dataclass
class Adjustments:
    id: int
    org_id: int
    reason: object = None
    delta: object = None
    approved_by: object = None
    note: object = None
