"""HTTP routes for pricing."""
from stocklattice.pricing import service


def register(router, auth):
    @router.get("/pricing/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/pricing")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/pricing/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
