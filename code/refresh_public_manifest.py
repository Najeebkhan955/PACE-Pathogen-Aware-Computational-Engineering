#!/usr/bin/env python3
"""Rebuild or verify the public SHA-256 manifest from Git-tracked files.

The manifest excludes only itself to avoid a self-referential checksum. All
other tracked files, including binary archives and generated study outputs,
are hashed as raw bytes. This utility does not modify any source or result
file.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "PUBLIC_REPOSITORY_FILE_SHA256.csv"
HEADER = ("relative_path", "bytes", "sha256")


def tracked_paths() -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=ROOT,
        check=True,
        stdout=subprocess.PIPE,
    )
    return sorted(
        path.decode("utf-8", errors="surrogateescape")
        for path in result.stdout.split(b"\0")
        if path and path.decode("utf-8", errors="surrogateescape")
        != "PUBLIC_REPOSITORY_FILE_SHA256.csv"
    )


def build_manifest() -> bytes:
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(HEADER)
    for relative_path in tracked_paths():
        path = ROOT / relative_path
        if not path.is_file():
            raise FileNotFoundError(
                f"Git-tracked path is missing or not a regular file: {relative_path}"
            )
        payload = path.read_bytes()
        writer.writerow(
            (relative_path, len(payload), hashlib.sha256(payload).hexdigest())
        )
    return output.getvalue().encode("utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="write the complete manifest")
    mode.add_argument("--check", action="store_true", help="verify the manifest exactly")
    args = parser.parse_args()

    expected = build_manifest()
    if args.write:
        MANIFEST.write_bytes(expected)
        print(
            f"Wrote {len(expected.splitlines()) - 1} tracked-file entries "
            f"to {MANIFEST.relative_to(ROOT)}"
        )
        return 0

    actual = MANIFEST.read_bytes() if MANIFEST.exists() else b""
    if actual != expected:
        print(
            "Public manifest is stale or incomplete. Run "
            "'python code/refresh_public_manifest.py --write'.",
            file=sys.stderr,
        )
        return 1
    print(f"Public manifest verified: {len(expected.splitlines()) - 1} tracked files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
