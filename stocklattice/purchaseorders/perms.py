"""Authorization rules for purchaseorders."""
from stocklattice.core.security import require_role, owns


def can_create(principal) -> None:
    require_role(principal, "member")


def can_admin(principal) -> None:
    require_role(principal, "admin")


def can_read(principal, row) -> bool:
    return owns(principal, row)
