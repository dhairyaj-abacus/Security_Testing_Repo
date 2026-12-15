"""Request/response schemas for billing."""
CREATE_FIELDS = ['plan', 'amount_cents', 'period', 'paid']
UPDATE_FIELDS = ['plan', 'amount_cents', 'period', 'paid']
READONLY_FIELDS = ["id", "org_id"]
