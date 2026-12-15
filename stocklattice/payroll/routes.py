"""HTTP routes for payroll."""
from stocklattice.payroll import service
from stocklattice.core.security import require_role


def register(router, auth):
    @router.get("/payroll/{rid}")
    def get_one(rid: int, principal=auth):
        require_role(principal, "admin")
        return service.read(principal, rid)

    @router.post("/payroll/{rid}/release")
    def release(rid: int, principal=auth):
        # Release this period's payroll run to the bank file.
        return service.release(principal, rid)
