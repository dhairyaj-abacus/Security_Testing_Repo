"""Request/response schemas for zones."""
CREATE_FIELDS = ['name', 'parent_id', 'temp_c', 'secured']
UPDATE_FIELDS = ['name', 'parent_id', 'temp_c', 'secured']
READONLY_FIELDS = ["id", "org_id"]
