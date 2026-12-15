"""Request/response schemas for carriers."""
CREATE_FIELDS = ['name', 'service', 'rate_cents', 'active']
UPDATE_FIELDS = ['name', 'service', 'rate_cents', 'active']
READONLY_FIELDS = ["id", "org_id"]
