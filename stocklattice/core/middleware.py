"""Request middleware: binds the verified principal to the request state."""
from stocklattice.core.security import Principal


def principal_from_session(session: dict) -> Principal:
    # session is produced by the auth layer after verifying the signed cookie.
    return Principal(user_id=session["uid"], org_id=session["org"], role=session["role"])
