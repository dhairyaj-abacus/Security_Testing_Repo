"""Data shapes for notifications."""
from dataclasses import dataclass


@dataclass
class Notifications:
    id: int
    org_id: int
    channel: object = None
    template: object = None
    sent: object = None
    read: object = None
