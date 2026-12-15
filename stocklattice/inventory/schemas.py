"""Request/response schemas for inventory."""
CREATE_FIELDS = ['sku', 'location', 'on_hand', 'reserved']
UPDATE_FIELDS = ['sku', 'location', 'on_hand', 'reserved']
READONLY_FIELDS = ["id", "org_id"]
