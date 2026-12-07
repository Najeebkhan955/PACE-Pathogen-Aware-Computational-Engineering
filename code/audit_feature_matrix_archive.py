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
import io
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
        npz_inventory = []
        npz_matrix_comparisons = []
        for name in members:
            if not name.lower().endswith(".npz"):
                continue
            with np.load(io.BytesIO(zf.read(name)), allow_pickle=False) as bundle:
                arrays = {key: bundle[key] for key in bundle.files}
                metadata = []
                sequence_arrays = {}
                matrix_arrays = {}
                for key in bundle.files:
                    try:
                        array = bundle[key]
                    except ValueError:
                        metadata.append({"key": key, "dtype": "object (not loaded; allow_pickle=False)"})
                        continue
                    metadata.append({
                        "key": key,
                        "shape": list(array.shape),
                        "dtype": str(array.dtype),
                    })
                    if array.ndim == 1 and array.dtype.kind in "US":
                        values = [x.decode("ascii") if isinstance(x, bytes) else str(x) for x in array.tolist()]
                        if values and all(
                            value and all(ch in "ACDEFGHIKLMNPQRSTVWY" for ch in value.upper())
                            and len(value) <= 150 for value in values
                        ):
                            sequence_arrays[key] = values
                    if array.ndim == 2 and array.dtype.kind in "fiu" and array.shape[1] == 90:
                        matrix_arrays[key] = array
                npz_inventory.append({"path": name, "arrays": metadata})
                for seq_key, sequences in sequence_arrays.items():
                    for matrix_key, matrix in matrix_arrays.items():
                        if len(sequences) != matrix.shape[0]:
                            continue
                        regenerated_archived = archived_module.featurize_many(sequences)
                        regenerated_current = current_module.featurize_many(sequences)
                        delta = matrix.astype(np.float64) - regenerated_current.astype(np.float64)
                        feature_differences = []
                        for column, feature_name in enumerate(current_module.FEATURE_NAMES):
                            col = delta[:, column]
                            max_abs = float(np.max(np.abs(col)))
                            if max_abs > 1e-8:
                                worst_row = int(np.argmax(np.abs(col)))
                                feature_differences.append({
                                    "feature": feature_name,
                                    "max_abs_difference": max_abs,
                                    "mean_abs_difference": float(np.mean(np.abs(col))),
                                    "n_rows_abs_diff_gt_1e-6": int(np.sum(np.abs(col) > 1e-6)),
                                    "worst_row_index": worst_row,
                                    "worst_sequence": sequences[worst_row],
                                    "archived_value": float(matrix[worst_row, column]),
                                    "regenerated_value": float(regenerated_current[worst_row, column]),
                                })
                        invalid_sequences = [
                            {"row": i, "sequence": seq}
                            for i, seq in enumerate(sequences)
                            if not seq or any(ch not in "ACDEFGHIKLMNPQRSTVWY" for ch in seq.upper())
                        ]
                        npz_matrix_comparisons.append({
                            "archive": name,
                            "sequence_array": seq_key,
                            "matrix_array": matrix_key,
                            "archive_matrix_dtype": str(matrix.dtype),
                            "n_rows": int(matrix.shape[0]),
                            "n_features": int(matrix.shape[1]),
                            "archived_engine_exact_match": bool(np.array_equal(matrix, regenerated_archived)),
                            "current_engine_exact_match_before_storage_cast": bool(np.array_equal(matrix, regenerated_current)),
                            "exact_match_after_cast_to_archive_dtype": bool(np.array_equal(matrix, regenerated_current.astype(matrix.dtype))),
                            "allclose_float32_tolerance": bool(np.allclose(matrix, regenerated_current, rtol=1e-6, atol=1e-7)),
                            "archived_engine_max_abs_difference": float(np.max(np.abs(delta))),
                            "max_relative_difference": float(np.max(np.abs(delta) / np.maximum(np.abs(regenerated_current.astype(np.float64)), 1e-12))),
                            "current_engine_max_abs_difference": float(np.max(np.abs(delta))),
                            "n_cells_abs_diff_gt_1e-6": int(np.sum(np.abs(delta) > 1e-6)),
                            "n_rows_with_any_abs_diff_gt_1e-6": int(np.sum(np.any(np.abs(delta) > 1e-6, axis=1))),
                            "feature_differences": sorted(feature_differences, key=lambda item: item["max_abs_difference"], reverse=True)[:15],
                            "invalid_or_noncanonical_sequence_count": len(invalid_sequences),
                            "invalid_or_noncanonical_sequence_examples": invalid_sequences[:10],
                            "sequence_length_min": min(map(len, sequences)),
                            "sequence_length_max": max(map(len, sequences)),
                        })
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
        "python_version": sys.version.split()[0],
        "numpy_version": np.__version__,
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
        "npz_array_inventory": npz_inventory,
        "npz_matrix_comparisons": npz_matrix_comparisons,
        "matrix_level_comparison": (
            "not_run_no_saved_feature_matrix_members_found"
            if not matrix_members else
            ("exact_row_level_matrix_comparison_completed" if npz_matrix_comparisons else "matrix_found_but_sequence_rows_not_available_for_direct_regeneration")
        ),
        "inventory_csv": args.inventory,
        "interpretation": (
            "The archived and current feature-engine implementations are functionally identical "
            "after the module import/docstring header, and the deterministic smoke panel matches "
            "exactly. Matrix comparisons report both raw float64-versus-stored comparisons and "
            "exact equality after casting regenerated values to the archive matrix dtype."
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
