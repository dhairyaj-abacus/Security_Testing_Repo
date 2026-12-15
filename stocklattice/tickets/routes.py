"""HTTP routes for tickets."""
from stocklattice.tickets import service


def register(router, auth):
    @router.get("/tickets/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/tickets")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/tickets/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
