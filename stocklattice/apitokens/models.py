"""Data shapes for apitokens."""
from dataclasses import dataclass


@dataclass
class Apitokens:
    id: int
    org_id: int
    label: object = None
    scopes: object = None
    last_used: object = None
    revoked: object = None
