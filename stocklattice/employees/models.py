"""Data shapes for employees."""
from dataclasses import dataclass


@dataclass
class Employees:
    id: int
    org_id: int
    name: object = None
    title: object = None
    department: object = None
    manager_id: object = None
