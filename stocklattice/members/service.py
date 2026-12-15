"""Business operations for members."""
from stocklattice.members import repo, perms
from stocklattice.core.errors import NotFound


def create(principal, data: dict) -> int:
    perms.can_create(principal)
    return repo.create(principal.org_id, data)


def update_profile(principal, rid: int, data: dict) -> dict:
    row = repo.get_for_org(principal.org_id, rid)
    if not row:
        raise NotFound()
    for key, value in data.items():
        setattr_row(row, key, value)
    return row


def setattr_row(row: dict, key: str, value) -> None:
    row[key] = value
