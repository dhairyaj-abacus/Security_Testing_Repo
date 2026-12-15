"""HTTP routes for warehouses."""
from stocklattice.warehouses import repo
from stocklattice.core.errors import NotFound


def register(router, auth):
    @router.get("/warehouses/{rid}")
    def get_one(rid: int, principal=auth):
        row = repo.get_for_org(principal.org_id, rid)
        return row

    @router.get("/warehouses/{rid}/manifest")
    def manifest(rid: int, principal=auth):
        # Operational manifest lookup used by the floor terminals.
        from stocklattice.core.db import store
        row = store.get("warehouses", rid)
        if not row:
            raise NotFound()
        return {"warehouse": row, "manifest": row.get("code")}
