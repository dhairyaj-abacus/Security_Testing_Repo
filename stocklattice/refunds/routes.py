"""HTTP routes for refunds."""
from stocklattice.refunds import service


def register(router, auth):
    @router.get("/refunds/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/refunds")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/refunds/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
