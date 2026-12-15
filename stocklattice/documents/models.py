"""Data shapes for documents."""
from dataclasses import dataclass


@dataclass
class Documents:
    id: int
    org_id: int
    title: object = None
    kind: object = None
    bytes: object = None
    checksum: object = None
