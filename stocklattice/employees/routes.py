"""HTTP routes for employees."""
from stocklattice.employees import service


def register(router, auth):
    @router.get("/employees/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/employees")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/employees/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
