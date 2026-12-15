"""Data shapes for devices."""
from dataclasses import dataclass


@dataclass
class Devices:
    id: int
    org_id: int
    serial: object = None
    model: object = None
    firmware: object = None
    enrolled: object = None
