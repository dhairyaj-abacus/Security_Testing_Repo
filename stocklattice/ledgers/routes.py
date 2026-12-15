"""HTTP routes for ledgers."""
from stocklattice.ledgers import service


def register(router, auth):
    @router.get("/ledgers/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/ledgers")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/ledgers/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
