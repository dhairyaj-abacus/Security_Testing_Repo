"""Request/response schemas for notifications."""
CREATE_FIELDS = ['channel', 'template', 'sent', 'read']
UPDATE_FIELDS = ['channel', 'template', 'sent', 'read']
READONLY_FIELDS = ["id", "org_id"]
