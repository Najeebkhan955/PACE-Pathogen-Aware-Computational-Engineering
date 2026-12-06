#!/usr/bin/env python3
"""Validate SHA-256 manifests and coverage of Git-tracked repository files.

The public and master manifests intentionally overlap. Coverage is evaluated
against their union so the same file need not be duplicated in both manifests.
The public manifest is excluded from its own coverage set to avoid a
self-referential checksum.
"""
from __future__ import annotations

import csv
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = ("MASTER_MANIFEST_SHA256.csv", "PUBLIC_REPOSITORY_FILE_SHA256.csv")
SELF_REFERENTIAL = {"PUBLIC_REPOSITORY_FILE_SHA256.csv"}


def read_manifest(path: Path) -> dict[str, tuple[int, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"relative_path", "bytes", "sha256"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"{path.name}: required columns are {sorted(required)}")
        rows: dict[str, tuple[int, str]] = {}
        for line_number, row in enumerate(reader, start=2):
            relative = row["relative_path"].strip()
            if not relative:
                raise ValueError(f"{path.name}:{line_number}: empty relative_path")
            if relative in rows:
                raise ValueError(f"{path.name}:{line_number}: duplicate path {relative}")
            rows[relative] = (int(row["bytes"]), row["sha256"].strip().lower())
        return rows


def tracked_paths() -> set[str]:
    result = subprocess.run(
        ["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True
    )
    return {item.decode("utf-8") for item in result.stdout.split(b"\0") if item}


def main() -> int:
    errors: list[str] = []
    manifest_rows: dict[str, dict[str, tuple[int, str]]] = {}
    for name in MANIFESTS:
        path = ROOT / name
        if not path.is_file():
            errors.append(f"MISSING MANIFEST {name}")
            continue
        try:
            manifest_rows[name] = read_manifest(path)
        except (OSError, ValueError, KeyError) as exc:
            errors.append(f"INVALID MANIFEST {name}: {exc}")

    for name, rows in manifest_rows.items():
        for relative, (expected_size, expected_hash) in rows.items():
            target = ROOT / relative
            if not target.is_file():
                errors.append(f"MISSING {name}: {relative}")
                continue
            actual_size = target.stat().st_size
            if actual_size != expected_size:
                errors.append(f"SIZE MISMATCH {name}: {relative} ({expected_size} != {actual_size})")
                continue
            actual_hash = hashlib.sha256(target.read_bytes()).hexdigest()
            if actual_hash != expected_hash:
                errors.append(f"HASH MISMATCH {name}: {relative}")

    try:
        tracked = tracked_paths()
    except (OSError, subprocess.CalledProcessError) as exc:
        errors.append(f"CANNOT ENUMERATE GIT-TRACKED FILES: {exc}")
        tracked = set()

    covered = set().union(*(set(rows) for rows in manifest_rows.values())) if manifest_rows else set()
    expected = tracked - SELF_REFERENTIAL
    unlisted = sorted(expected - covered)
    obsolete = sorted(covered - tracked - SELF_REFERENTIAL)
    for relative in unlisted:
        errors.append(f"UNLISTED TRACKED FILE: {relative}")
    for relative in obsolete:
        errors.append(f"OBSOLETE MANIFEST ENTRY: {relative}")

    print(
        f"Tracked files: {len(tracked)} | covered by manifest union: "
        f"{len(expected & covered)} / {len(expected)} | unlisted: {len(unlisted)} | "
        f"obsolete: {len(obsolete)} | errors: {len(errors)}"
    )
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
