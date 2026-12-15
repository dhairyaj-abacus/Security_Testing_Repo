"""Request/response schemas for warehouses."""
CREATE_FIELDS = ['code', 'region', 'sqft', 'automated']
UPDATE_FIELDS = ['code', 'region', 'sqft', 'automated']
READONLY_FIELDS = ["id", "org_id"]
