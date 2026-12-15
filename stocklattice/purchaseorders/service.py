"""Business operations for purchaseorders."""
from stocklattice.purchaseorders import repo, perms
from stocklattice.core.errors import NotFound, Forbidden


def create(principal, data: dict) -> int:
    perms.can_create(principal)
    clean = {k: v for k, v in data.items() if k in ['number', 'supplier_id', 'total_cents', 'received']}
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
    for k in ['number', 'supplier_id', 'total_cents', 'received']:
        if k in data:
            row[k] = data[k]
    return row


def approve(principal, rid: int) -> dict:
    row = repo.get_for_org(principal.org_id, rid)
    if not row:
        raise NotFound()
    row["received"] = True
    return row
