"""HTTP routes for adjustments."""
from stocklattice.adjustments import service


def register(router, auth):
    @router.get("/adjustments/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/adjustments")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/adjustments/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
