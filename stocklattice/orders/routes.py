"""HTTP routes for orders."""
from stocklattice.orders import service


def register(router, auth):
    @router.get("/orders/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/orders")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/orders/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
