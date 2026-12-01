#!/usr/bin/env python3
"""Build a CSV ledger for files in evidence/recovered (synthetic or authorized exports)."""
import csv
import hashlib
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECOVERED = ROOT / "evidence" / "recovered"
OUTPUT = ROOT / "evidence" / "metadata" / "evidence_ledger.csv"

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in RECOVERED.rglob("*") if p.is_file())
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with OUTPUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["evidence_id","item","source","sha256","format","status","timestamp_utc","recovered_by","notes"])
        for i, path in enumerate(files, 1):
            writer.writerow([
                f"EV-{i:03d}", path.name, str(path.relative_to(ROOT)), digest(path),
                path.suffix.lstrip(".").upper() or "UNKNOWN", "REVIEW_REQUIRED",
                now, "ENTER_EXAMINER_NAME", "Describe actual source and method; do not assume recovery."
            ])
    print(f"Wrote {len(files)} entries to {OUTPUT}")

if __name__ == "__main__":
    main()
