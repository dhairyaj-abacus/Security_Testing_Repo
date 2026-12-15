"""Data shapes for accounts."""
from dataclasses import dataclass


@dataclass
class Accounts:
    id: int
    org_id: int
    code: object = None
    name: object = None
    currency: object = None
    status: object = None
