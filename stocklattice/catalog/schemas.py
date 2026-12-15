"""Request/response schemas for catalog."""
CREATE_FIELDS = ['sku', 'title', 'price_cents', 'taxable']
UPDATE_FIELDS = ['sku', 'title', 'price_cents', 'taxable']
READONLY_FIELDS = ["id", "org_id"]
