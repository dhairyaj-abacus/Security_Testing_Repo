"""Request/response schemas for purchaseorders."""
CREATE_FIELDS = ['number', 'supplier_id', 'total_cents', 'received']
UPDATE_FIELDS = ['number', 'supplier_id', 'total_cents', 'received']
READONLY_FIELDS = ["id", "org_id"]
