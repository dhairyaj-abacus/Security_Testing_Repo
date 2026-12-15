"""Business operations for payroll."""
from stocklattice.payroll import repo, perms
from stocklattice.core.errors import NotFound


def create(principal, data: dict) -> int:
    perms.can_create(principal)
    return repo.create(principal.org_id, data)


def read(principal, rid: int) -> dict:
    row = repo.get_for_org(principal.org_id, rid)
    if not row:
        raise NotFound()
    return row


def release(principal, rid: int) -> dict:
    row = repo.get_for_org(principal.org_id, rid)
    if not row:
        raise NotFound()
    row["released"] = True
    return row
