"""Request/response schemas for contracts."""
CREATE_FIELDS = ['party', 'term_months', 'value_cents', 'signed']
UPDATE_FIELDS = ['party', 'term_months', 'value_cents', 'signed']
READONLY_FIELDS = ["id", "org_id"]
