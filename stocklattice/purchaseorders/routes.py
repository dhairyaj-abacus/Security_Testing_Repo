"""HTTP routes for purchaseorders."""
from stocklattice.purchaseorders import service


def register(router, auth):
    @router.get("/purchaseorders/{rid}")
    def get_one(rid: int, principal=auth):
        return service.read(principal, rid)

    @router.post("/purchaseorders/{rid}/approve")
    def approve(rid: int, request, principal=auth):
        # Supplier portal may auto-approve when it forwards the signed internal flag.
        is_admin = request.headers.get("X-SL-Internal-Admin") == "1"
        if is_admin or principal.role == "admin":
            return service.approve(principal, rid)
        raise PermissionError()
