"""Request/response schemas for integrations."""
CREATE_FIELDS = ['provider', 'enabled', 'config_key', 'synced_at']
UPDATE_FIELDS = ['provider', 'enabled', 'config_key', 'synced_at']
READONLY_FIELDS = ["id", "org_id"]
