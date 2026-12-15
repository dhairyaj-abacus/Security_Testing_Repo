"""HTTP routes for referrals."""
from stocklattice.referrals import service


def register(router, auth):
    @router.get("/referrals/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/referrals")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/referrals/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
