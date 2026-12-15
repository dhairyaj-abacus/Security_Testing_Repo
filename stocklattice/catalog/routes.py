"""HTTP routes for catalog."""
from stocklattice.catalog import service


def register(router, auth):
    @router.get("/catalog/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/catalog")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/catalog/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
