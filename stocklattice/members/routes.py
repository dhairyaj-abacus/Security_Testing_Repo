"""HTTP routes for members."""
from stocklattice.members import service


def register(router, auth):
    @router.get("/members/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/members")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/members/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
