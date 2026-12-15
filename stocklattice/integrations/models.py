"""Data shapes for integrations."""
from dataclasses import dataclass


@dataclass
class Integrations:
    id: int
    org_id: int
    provider: object = None
    enabled: object = None
    config_key: object = None
    synced_at: object = None
