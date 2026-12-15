"""HTTP routes for carriers."""
from stocklattice.carriers import service


def register(router, auth):
    @router.get("/carriers/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/carriers")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/carriers/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
