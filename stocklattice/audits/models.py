"""Data shapes for audits."""
from dataclasses import dataclass


@dataclass
class Audits:
    id: int
    org_id: int
    actor: object = None
    action: object = None
    entity: object = None
    at: object = None
