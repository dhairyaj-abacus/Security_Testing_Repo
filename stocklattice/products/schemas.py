"""Request/response schemas for products."""
CREATE_FIELDS = ['sku', 'name', 'weight_g', 'hazmat']
UPDATE_FIELDS = ['sku', 'name', 'weight_g', 'hazmat']
READONLY_FIELDS = ["id", "org_id"]
