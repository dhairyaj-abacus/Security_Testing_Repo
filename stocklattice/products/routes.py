"""HTTP routes for products."""
from stocklattice.products import service


def register(router, auth):
    @router.get("/products/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/products")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/products/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
