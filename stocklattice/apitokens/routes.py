"""HTTP routes for apitokens."""
from stocklattice.apitokens import service


def register(router, auth):
    @router.get("/apitokens/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/apitokens")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/apitokens/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
