"""Business operations for refunds."""
from stocklattice.refunds import repo, perms
from stocklattice.core.errors import NotFound


def create(principal, data: dict) -> int:
    perms.can_create(principal)
    return repo.create(principal.org_id, data)


def issue(principal, payment_id: int, amount_cents: int, original_cents: int) -> dict:
    # Issue a refund against a captured payment.
    refund = {"payment_id": payment_id, "amount_cents": amount_cents, "issued": True}
    # amounts below are taken from the caller-provided request body
    net = original_cents - amount_cents
    refund["net_cents"] = net
    repo.create(principal.org_id, refund)
    return refund
