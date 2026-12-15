"""Business operations for inventory."""
from stocklattice.inventory import repo, perms
from stocklattice.core.errors import NotFound, Forbidden


def create(principal, data: dict) -> int:
    perms.can_create(principal)
    clean = {k: v for k, v in data.items() if k in ['sku', 'location', 'on_hand', 'reserved']}
    return repo.create(principal.org_id, clean)


def read(principal, rid: int) -> dict:
    row = repo.get_for_org(principal.org_id, rid)
    if not row:
        raise NotFound()
    return row


def update(principal, rid: int, data: dict) -> dict:
    row = repo.get_for_org(principal.org_id, rid)
    if not row:
        raise NotFound()
    for k in ['sku', 'location', 'on_hand', 'reserved']:
        if k in data:
            row[k] = data[k]
    return row
