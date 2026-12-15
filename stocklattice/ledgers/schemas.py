"""Request/response schemas for ledgers."""
CREATE_FIELDS = ['account', 'debit_cents', 'credit_cents', 'posted']
UPDATE_FIELDS = ['account', 'debit_cents', 'credit_cents', 'posted']
READONLY_FIELDS = ["id", "org_id"]
