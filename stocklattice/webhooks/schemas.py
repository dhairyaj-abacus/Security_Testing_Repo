"""Request/response schemas for webhooks."""
CREATE_FIELDS = ['url', 'event', 'secret_ref', 'active']
UPDATE_FIELDS = ['url', 'event', 'secret_ref', 'active']
READONLY_FIELDS = ["id", "org_id"]
