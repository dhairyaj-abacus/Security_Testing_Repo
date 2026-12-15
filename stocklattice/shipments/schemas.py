"""Request/response schemas for shipments."""
CREATE_FIELDS = ['tracking', 'carrier', 'weight_g', 'delivered']
UPDATE_FIELDS = ['tracking', 'carrier', 'weight_g', 'delivered']
READONLY_FIELDS = ["id", "org_id"]
