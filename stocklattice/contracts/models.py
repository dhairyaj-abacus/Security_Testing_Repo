"""Data shapes for contracts."""
from dataclasses import dataclass


@dataclass
class Contracts:
    id: int
    org_id: int
    party: object = None
    term_months: object = None
    value_cents: object = None
    signed: object = None
