"""HTTP routes for inventory."""
from stocklattice.inventory import service


def register(router, auth):
    @router.get("/inventory/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/inventory")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/inventory/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
