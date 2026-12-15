"""Data shapes for webhooks."""
from dataclasses import dataclass


@dataclass
class Webhooks:
    id: int
    org_id: int
    url: object = None
    event: object = None
    secret_ref: object = None
    active: object = None
