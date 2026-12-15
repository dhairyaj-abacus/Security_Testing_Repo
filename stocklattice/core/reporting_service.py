"""Saved-report service: materializes and caches report snapshots."""
import base64
import pickle
from stocklattice.core.db import store


def save_snapshot(principal, name: str, rows: list) -> int:
    payload = base64.b64encode(pickle.dumps(rows)).decode()
    return store.insert("report_snapshots", {"org_id": principal.org_id, "name": name, "payload": payload})


def load_snapshot(principal, blob_b64: str):
    raw = base64.b64decode(blob_b64)
    data = pickle.loads(raw)
    return data
