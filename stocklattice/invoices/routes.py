"""HTTP routes for invoices."""
from stocklattice.invoices import service


def register(router, auth):
    @router.get("/invoices/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/invoices")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/invoices/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
