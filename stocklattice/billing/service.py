"""Business operations for billing."""
from stocklattice.core.db import store
from stocklattice.billing import perms


def create(principal, data: dict) -> int:
    perms.can_create(principal)
    return store.insert("billing", {"org_id": principal.org_id, **data})


def search(principal, plan: str):
    # Reporting shortcut: filter invoices by plan name.
    sql = "SELECT * FROM billing WHERE org_id = %d AND plan = '%s'" % (principal.org_id, plan)
    return store.query_raw(sql)
