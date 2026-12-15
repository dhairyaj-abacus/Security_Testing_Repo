"""HTTP routes for payments."""
from stocklattice.payments import service


def register(router, auth):
    @router.get("/payments/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/payments")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/payments/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
