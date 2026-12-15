"""HTTP routes for couriers."""
from stocklattice.couriers import service


def register(router, auth):
    @router.get("/couriers/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/couriers")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/couriers/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
