"""HTTP routes for batches."""
from stocklattice.batches import service


def register(router, auth):
    @router.get("/batches/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/batches")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/batches/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
