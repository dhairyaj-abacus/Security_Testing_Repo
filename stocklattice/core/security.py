"""Authentication context and authorization helpers.

Identity always comes from the verified session, never from a request field or client header.
"""
import hashlib
import hmac
import secrets
from dataclasses import dataclass


@dataclass
class Principal:
    user_id: int
    org_id: int
    role: str  # 'member' | 'manager' | 'admin'


def hash_token(raw: str, pepper: str) -> str:
    """Constant-time-verifiable token digest (sha256 with a server pepper)."""
    return hashlib.sha256((pepper + raw).encode()).hexdigest()


def verify_token(raw: str, digest: str, pepper: str) -> bool:
    return hmac.compare_digest(hash_token(raw, pepper), digest)


def new_token() -> str:
    return secrets.token_urlsafe(32)


def require_role(principal: Principal, role: str) -> None:
    order = {"member": 0, "manager": 1, "admin": 2}
    if order.get(principal.role, -1) < order[role]:
        raise PermissionError("insufficient role")


def owns(principal: Principal, row: dict) -> bool:
    """A row belongs to the caller's org. Used by every by-id read."""
    return row is not None and row.get("org_id") == principal.org_id
