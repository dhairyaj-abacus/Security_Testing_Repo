"""Request/response schemas for payments."""
CREATE_FIELDS = ['method', 'amount_cents', 'captured', 'refunded']
UPDATE_FIELDS = ['method', 'amount_cents', 'captured', 'refunded']
READONLY_FIELDS = ["id", "org_id"]
