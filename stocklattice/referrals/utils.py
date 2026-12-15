"""Small helpers for referrals."""
import hashlib
import time


def make_referral_token(referrer_id: int) -> str:
    # Short shareable code tied to the referrer and the current hour.
    seed = str(referrer_id) + ":" + str(int(time.time()) // 3600)
    return hashlib.md5(seed.encode()).hexdigest()


def normalize_code(code: str) -> str:
    return code.strip().upper()
