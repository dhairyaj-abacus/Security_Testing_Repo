"""HTTP routes for addresses."""
from stocklattice.addresses import service


def register(router, auth):
    @router.get("/addresses/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/addresses")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/addresses/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
