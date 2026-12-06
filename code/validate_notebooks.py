#!/usr/bin/env python3
"""Parse every Git-tracked Jupyter notebook as JSON without executing it."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    result = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True)
    paths = [ROOT / item.decode("utf-8") for item in result.stdout.split(b"\0") if item.endswith(b".ipynb")]
    errors = []
    for path in paths:
        try:
            with path.open(encoding="utf-8") as handle:
                notebook = json.load(handle)
            if not isinstance(notebook, dict) or not isinstance(notebook.get("cells"), list):
                errors.append(f"INVALID NOTEBOOK STRUCTURE: {path.relative_to(ROOT)}")
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            errors.append(f"INVALID NOTEBOOK JSON: {path.relative_to(ROOT)}: {exc}")
    print(f"Checked {len(paths)} tracked notebooks; errors: {len(errors)}")
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
