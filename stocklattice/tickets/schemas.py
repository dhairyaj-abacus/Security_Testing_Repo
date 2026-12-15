"""Request/response schemas for tickets."""
CREATE_FIELDS = ['subject', 'severity', 'requester_id', 'closed']
UPDATE_FIELDS = ['subject', 'severity', 'requester_id', 'closed']
READONLY_FIELDS = ["id", "org_id"]
