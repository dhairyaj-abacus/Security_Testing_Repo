"""Data shapes for tasks."""
from dataclasses import dataclass


@dataclass
class Tasks:
    id: int
    org_id: int
    title: object = None
    assignee_id: object = None
    priority: object = None
    done: object = None
