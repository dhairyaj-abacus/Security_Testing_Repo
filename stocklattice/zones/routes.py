"""HTTP routes for zones."""
from stocklattice.zones import service


def register(router, auth):
    @router.get("/zones/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/zones")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/zones/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
