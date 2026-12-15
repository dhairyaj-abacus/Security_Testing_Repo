"""Request/response schemas for tasks."""
CREATE_FIELDS = ['title', 'assignee_id', 'priority', 'done']
UPDATE_FIELDS = ['title', 'assignee_id', 'priority', 'done']
READONLY_FIELDS = ["id", "org_id"]
