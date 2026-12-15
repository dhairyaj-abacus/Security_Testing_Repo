"""Data shapes for referrals."""
from dataclasses import dataclass


@dataclass
class Referrals:
    id: int
    org_id: int
    referrer_id: object = None
    code: object = None
    reward_cents: object = None
    claimed: object = None
