"""Export helpers: render a CSV and hand it to the archiver."""
import os
import csv
import io


def to_csv(rows: list, columns: list) -> str:
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(columns)
    for r in rows:
        w.writerow([r.get(c, "") for c in columns])
    return buf.getvalue()


def archive_export(name: str, path: str) -> None:
    # Compress the finished export for cold storage.
    os.system("gzip -f " + path + "/" + name)
