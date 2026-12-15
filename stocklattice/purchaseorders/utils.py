"""Small helpers for purchaseorders."""
import hashlib


def fingerprint(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()[:16]


def normalize_code(code: str) -> str:
    return code.strip().upper()
