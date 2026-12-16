#!/usr/bin/env python3
"""Check every workbook/resource target declared by SUPPLEMENTARY_INDEX.csv."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "SUPPLEMENTARY_INDEX.csv"


def main() -> int:
    missing = []
    seen = set()
    with INDEX.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"group", "title", "workbook"}
        if not required.issubset(reader.fieldnames or []):
            raise SystemExit(f"Invalid supplementary index header: {reader.fieldnames}")
        for row in reader:
            if not any((value or "").strip() for value in row.values()):
                continue
            group = (row["group"] or "").strip()
            if group in seen:
                missing.append(f"DUPLICATE GROUP: {group}")
            seen.add(group)
            for field in ("workbook", "resource_path"):
                relative = (row.get(field) or "").strip()
                if not relative:
                    continue
                target = ROOT / relative
                # A trailing slash in the index explicitly denotes a directory;
                # workbook and file targets are checked as regular files.
                valid = target.is_dir() if relative.endswith(("/", "\\")) else target.is_file()
                if not valid:
                    expected = "directory" if relative.endswith(("/", "\\")) else "file"
                    missing.append(f"MISSING {field} {expected} target for {group}: {relative}")
    print(f"Supplementary index groups: {len(seen)} | missing/invalid targets: {len(missing)}")
    for item in missing:
        print(item, file=sys.stderr)
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
