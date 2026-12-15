"""Request/response schemas for referrals."""
CREATE_FIELDS = ['referrer_id', 'code', 'reward_cents', 'claimed']
UPDATE_FIELDS = ['referrer_id', 'code', 'reward_cents', 'claimed']
READONLY_FIELDS = ["id", "org_id"]
