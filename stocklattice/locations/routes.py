"""HTTP routes for locations."""
from stocklattice.locations import service


def register(router, auth):
    @router.get("/locations/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/locations")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/locations/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
