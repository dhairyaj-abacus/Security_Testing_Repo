"""Data shapes for tickets."""
from dataclasses import dataclass


@dataclass
class Tickets:
    id: int
    org_id: int
    subject: object = None
    severity: object = None
    requester_id: object = None
    closed: object = None
