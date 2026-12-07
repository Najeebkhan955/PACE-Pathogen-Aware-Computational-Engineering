#!/usr/bin/env python3
"""Audit archived PACE feature-engine provenance and available feature matrices.

The audit is deliberately non-destructive. It reconstructs the split S06 archive
inside the CI workspace, verifies hashes, compares archived/current feature
implementations, and inventories archived matrices. It never overwrites source
files or treats a smoke-test match as a matrix-level reproduction.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import subprocess
import sys
import zipfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "S06/DATA/PACE_Phase8_ESM2_results.zip"
ARCHIVED_ENGINE = ROOT / "S12/DATA/pace_original_features.py"
CURRENT_ENGINE = ROOT / "code/original_PACE/features.py"
MANIFEST = ROOT / "S06/DATA/manifest.json"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load feature module: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def import_body(source: str) -> str:
    marker = "import numpy as np"
    index = source.find(marker)
    if index < 0:
        raise RuntimeError("Feature module has no expected NumPy import marker")
    return source[index:].strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="results/reports/feature_matrix_archive_audit.json")
    parser.add_argument("--inventory", default="results/reports/feature_matrix_archive_inventory.csv")
    args = parser.parse_args()

    # Rebuild and hash-check all split research archives in the ephemeral CI workspace.
    subprocess.run([sys.executable, str(ROOT / "code/reassemble_archives.py")], cwd=ROOT, check=True)
    if not ARCHIVE.is_file():
        raise FileNotFoundError(ARCHIVE)

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    archived_bytes = ARCHIVED_ENGINE.read_bytes()
    current_bytes = CURRENT_ENGINE.read_bytes()
    expected_input_hash = manifest.get("input_feature_sha256")
    archived_hash = sha256_bytes(archived_bytes)

    archived_source = archived_bytes.decode("utf-8")
    current_source = current_bytes.decode("utf-8")
    archived_body = import_body(archived_source)
    current_body = import_body(current_source)
    functional_source_identical = archived_body == current_body

    archived_module = load_module(ARCHIVED_ENGINE, "pace_archived_feature_engine")
    current_module = load_module(CURRENT_ENGINE, "pace_current_feature_engine")
    names_identical = list(archived_module.FEATURE_NAMES) == list(current_module.FEATURE_NAMES)

    panel = [
        "ACDEFGHIKLMNPQRSTVWY",
        "GIGKFLHSAKKFGKAFVGEIMNS",
        "KWKLFKKIEKVGQNIRDGIIKAGPAVAVVGQATQIAK",
        "RRWQWRMKKLG",
        "FLPLIGRVLSGIL",
    ]
    X_archived = archived_module.featurize_many(panel)
    X_current = current_module.featurize_many(panel)
    smoke_exact = bool(
        X_archived.shape == X_current.shape
        and np.array_equal(X_archived, X_current)
        and np.isfinite(X_archived).all()
    )

    with zipfile.ZipFile(ARCHIVE, "r") as zf:
        bad_member = zf.testzip()
        if bad_member:
            raise RuntimeError(f"Corrupt ZIP member: {bad_member}")
        members = zf.namelist()
        matrix_members = [
            name for name in members
            if name.lower().endswith((".npy", ".npz"))
            or ("feature" in name.lower() and name.lower().endswith((".csv", ".parquet", ".feather")))
            or any(token in name.lower() for token in ("x_train", "x_test", "x_external", "xtr", "xte", "xex"))
        ]
        sequence_members = [
            name for name in members
            if name.lower().endswith((".fa", ".fasta", ".faa", ".csv", ".tsv"))
            and any(token in name.lower() for token in ("train", "test", "external", "sequence", "amp", "nonamp"))
        ]
        embedded_engine_hashes = []
        for name in members:
            lower = name.lower()
            if lower.endswith(".py") and ("feature" in lower or "descriptor" in lower):
                data = zf.read(name)
                embedded_engine_hashes.append({
                    "path": name,
                    "sha256": sha256_bytes(data),
                    "matches_manifest_input_feature_hash": sha256_bytes(data) == expected_input_hash,
                })

    # Inventory is explicit: archive contents are reported rather than guessed.
    inventory_path = ROOT / args.inventory
    inventory_path.parent.mkdir(parents=True, exist_ok=True)
    with inventory_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["path", "suffix", "bytes", "matrix_candidate"])
        writer.writeheader()
        with zipfile.ZipFile(ARCHIVE, "r") as zf:
            for info in zf.infolist():
                lower = info.filename.lower()
                candidate = (
                    lower.endswith((".npy", ".npz", ".parquet", ".feather"))
                    or ("feature" in lower and lower.endswith((".csv", ".tsv")))
                    or any(token in lower for token in ("x_train", "x_test", "x_external", "xtr", "xte", "xex"))
                )
                writer.writerow({
                    "path": info.filename,
                    "suffix": Path(info.filename).suffix,
                    "bytes": info.file_size,
                    "matrix_candidate": candidate,
                })

    result = {
        "audit": "PACE archived-versus-regenerated feature-engine audit",
        "archive": str(ARCHIVE.relative_to(ROOT)),
        "archive_sha256": sha256_bytes(ARCHIVE.read_bytes()),
        "archive_bytes": ARCHIVE.stat().st_size,
        "manifest_model": manifest.get("model"),
        "manifest_model_revision": manifest.get("model_revision"),
        "manifest_input_feature_sha256": expected_input_hash,
        "archived_feature_engine_sha256": archived_hash,
        "archived_engine_matches_manifest_hash": archived_hash == expected_input_hash,
        "current_feature_engine_sha256": sha256_bytes(current_bytes),
        "functional_source_identical_after_import": functional_source_identical,
        "feature_names_identical": names_identical,
        "feature_count_archived": len(archived_module.FEATURE_NAMES),
        "feature_count_current": len(current_module.FEATURE_NAMES),
        "smoke_panel_n": len(panel),
        "smoke_matrix_shape": list(X_archived.shape),
        "smoke_matrix_exact_match": smoke_exact,
        "zip_member_count": len(members),
        "zip_integrity": "passed",
        "matrix_candidate_members": matrix_members,
        "sequence_candidate_members": sequence_members,
        "embedded_feature_source_candidates": embedded_engine_hashes,
        "matrix_level_comparison": (
            "not_run_no_saved_feature_matrix_members_found"
            if not matrix_members else
            "candidate_matrix_members_found_require_schema_mapping_before_numeric_comparison"
        ),
        "inventory_csv": args.inventory,
        "interpretation": (
            "The archived and current feature-engine implementations are functionally identical "
            "after the module import/docstring header, and the deterministic smoke panel matches "
            "exactly. This is not a full archived-matrix reproduction unless archived matrix "
            "arrays and their exact sequence row order are available and compared."
        ),
    }

    if not result["archived_engine_matches_manifest_hash"]:
        raise RuntimeError("Archived feature-engine SHA-256 does not match S06 manifest.")
    if not functional_source_identical or not names_identical or not smoke_exact:
        raise RuntimeError("Archived/current feature-engine equivalence check failed.")

    output_path = ROOT / args.output
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
