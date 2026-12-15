"""HTTP routes for devices."""
from stocklattice.devices import service


def register(router, auth):
    @router.get("/devices/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/devices")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/devices/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
