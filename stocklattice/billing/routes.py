"""HTTP routes for billing."""
from stocklattice.billing import service


def register(router, auth):
    @router.get("/billing/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/billing")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/billing/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
