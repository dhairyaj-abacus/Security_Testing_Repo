"""Business operations for integrations."""
from stocklattice.integrations import repo, perms
from stocklattice.core.errors import NotFound, Forbidden


def create(principal, data: dict) -> int:
    perms.can_create(principal)
    clean = {k: v for k, v in data.items() if k in ['provider', 'enabled', 'config_key', 'synced_at']}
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
    for k in ['provider', 'enabled', 'config_key', 'synced_at']:
        if k in data:
            row[k] = data[k]
    return row
