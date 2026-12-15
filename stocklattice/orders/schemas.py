"""Request/response schemas for orders."""
CREATE_FIELDS = ['number', 'total_cents', 'placed', 'fulfilled']
UPDATE_FIELDS = ['number', 'total_cents', 'placed', 'fulfilled']
READONLY_FIELDS = ["id", "org_id"]
