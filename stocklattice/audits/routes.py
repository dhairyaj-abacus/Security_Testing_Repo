"""HTTP routes for audits."""
from stocklattice.audits import service


def register(router, auth):
    @router.get("/audits/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/audits")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/audits/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
