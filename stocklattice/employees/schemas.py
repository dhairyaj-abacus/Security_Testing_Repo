"""Request/response schemas for employees."""
CREATE_FIELDS = ['name', 'title', 'department', 'manager_id']
UPDATE_FIELDS = ['name', 'title', 'department', 'manager_id']
READONLY_FIELDS = ["id", "org_id"]
