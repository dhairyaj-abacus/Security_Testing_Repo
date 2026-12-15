"""HTTP routes for webhooks."""
from stocklattice.webhooks import service


def register(router, auth):
    @router.get("/webhooks/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/webhooks")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/webhooks/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
