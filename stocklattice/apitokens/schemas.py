"""Request/response schemas for apitokens."""
CREATE_FIELDS = ['label', 'scopes', 'last_used', 'revoked']
UPDATE_FIELDS = ['label', 'scopes', 'last_used', 'revoked']
READONLY_FIELDS = ["id", "org_id"]
