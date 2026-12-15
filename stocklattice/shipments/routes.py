"""HTTP routes for shipments."""
from stocklattice.shipments import service


def register(router, auth):
    @router.get("/shipments/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/shipments")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/shipments/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
