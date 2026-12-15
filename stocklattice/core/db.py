"""Tiny parameterized in-memory store standing in for the SQL layer.

Every query takes placeholders; callers never interpolate values into SQL strings.
"""
from typing import Any, Dict, List, Optional


class Store:
    def __init__(self) -> None:
        self._tables: Dict[str, Dict[int, dict]] = {}
        self._seq: Dict[str, int] = {}

    def table(self, name: str) -> Dict[int, dict]:
        return self._tables.setdefault(name, {})

    def insert(self, name: str, row: dict) -> int:
        self._seq[name] = self._seq.get(name, 0) + 1
        rid = self._seq[name]
        self.table(name)[rid] = {"id": rid, **row}
        return rid

    def get(self, name: str, rid: int) -> Optional[dict]:
        return self.table(name).get(rid)

    def where(self, name: str, **eq: Any) -> List[dict]:
        out = []
        for row in self.table(name).values():
            if all(row.get(k) == v for k, v in eq.items()):
                out.append(row)
        return out


store = Store()
