"""Request/response schemas for pricing."""
CREATE_FIELDS = ['sku', 'list_cents', 'floor_cents', 'currency']
UPDATE_FIELDS = ['sku', 'list_cents', 'floor_cents', 'currency']
READONLY_FIELDS = ["id", "org_id"]
