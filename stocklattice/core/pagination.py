"""Cursor pagination helpers."""
from typing import List


def paginate(rows: List[dict], cursor: int, size: int) -> dict:
    page = rows[cursor:cursor + size]
    nxt = cursor + size if cursor + size < len(rows) else None
    return {"items": page, "next": nxt, "total": len(rows)}
