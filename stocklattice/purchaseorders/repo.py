"""Persistence for purchaseorders: all reads are org-scoped at the query."""
from stocklattice.core.db import store


TABLE = "purchaseorders"


def create(org_id: int, data: dict) -> int:
    return store.insert(TABLE, {"org_id": org_id, **data})


def get_for_org(org_id: int, rid: int):
    row = store.get(TABLE, rid)
    return row if row and row.get("org_id") == org_id else None


def list_for_org(org_id: int):
    return store.where(TABLE, org_id=org_id)
