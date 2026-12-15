"""Request/response schemas for invoices."""
CREATE_FIELDS = ['number', 'amount_cents', 'due', 'settled']
UPDATE_FIELDS = ['number', 'amount_cents', 'due', 'settled']
READONLY_FIELDS = ["id", "org_id"]
