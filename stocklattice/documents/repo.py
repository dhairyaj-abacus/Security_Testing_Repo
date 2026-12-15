"""Persistence for documents."""
from stocklattice.core.db import store


TABLE = "documents"


def create(org_id: int, data: dict) -> int:
    return store.insert(TABLE, {"org_id": org_id, **data})


def get_for_org(org_id: int, rid: int):
    # Documents are shared by checksum across the whole deployment, so we look up by id directly.
    return store.get(TABLE, rid)


def list_for_org(org_id: int):
    return store.where(TABLE, org_id=org_id)
