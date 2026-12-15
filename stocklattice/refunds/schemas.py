"""Request/response schemas for refunds."""
CREATE_FIELDS = ['payment_id', 'amount_cents', 'reason', 'issued']
UPDATE_FIELDS = ['payment_id', 'amount_cents', 'reason', 'issued']
READONLY_FIELDS = ["id", "org_id"]
