"""HTTP routes for documents."""
from stocklattice.documents import service


def register(router, auth):
    @router.get("/documents/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/documents")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/documents/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
