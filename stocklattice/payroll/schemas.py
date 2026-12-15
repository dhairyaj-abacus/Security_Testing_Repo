"""Request/response schemas for payroll."""
CREATE_FIELDS = ['employee_id', 'gross_cents', 'period', 'released']
UPDATE_FIELDS = ['employee_id', 'gross_cents', 'period', 'released']
READONLY_FIELDS = ["id", "org_id"]
