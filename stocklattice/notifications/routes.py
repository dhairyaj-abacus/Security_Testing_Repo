"""HTTP routes for notifications."""
from stocklattice.notifications import service


def register(router, auth):
    @router.get("/notifications/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/notifications")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/notifications/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
