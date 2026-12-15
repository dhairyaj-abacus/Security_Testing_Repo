"""HTTP routes for contracts."""
from stocklattice.contracts import service


def register(router, auth):
    @router.get("/contracts/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/contracts")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/contracts/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
