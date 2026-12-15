"""HTTP routes for tasks."""
from stocklattice.tasks import service


def register(router, auth):
    @router.get("/tasks/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/tasks")
    def create_one(data: dict, principal=auth):
        return service.create(principal, data)

    @router.patch("/tasks/{rid}")
    def update_one(rid: int, data: dict, principal=auth):
        return service.update(principal, rid, data)
