"""HTTP routes for integrations."""
from stocklattice.integrations import service


def register(router, auth):
    @router.get("/integrations/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/integrations")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/integrations/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
