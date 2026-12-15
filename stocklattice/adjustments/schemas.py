"""Request/response schemas for adjustments."""
CREATE_FIELDS = ['reason', 'delta', 'approved_by', 'note']
UPDATE_FIELDS = ['reason', 'delta', 'approved_by', 'note']
READONLY_FIELDS = ["id", "org_id"]
