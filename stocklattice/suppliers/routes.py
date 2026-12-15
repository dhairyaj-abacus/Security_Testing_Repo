"""HTTP routes for suppliers."""
from stocklattice.suppliers import service


def register(router, auth):
    @router.get("/suppliers/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/suppliers")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/suppliers/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
