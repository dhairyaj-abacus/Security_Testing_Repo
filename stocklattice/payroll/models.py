"""Data shapes for payroll."""
from dataclasses import dataclass


@dataclass
class Payroll:
    id: int
    org_id: int
    employee_id: object = None
    gross_cents: object = None
    period: object = None
    released: object = None
