"""Preflight checks and SHA-256 provenance for original PACE source inputs."""
import csv
import hashlib
from pathlib import Path

REQUIRED_SOURCE_FILES = (
    "AMPlify-master/data/AMPlify_AMP_train_common.fa",
    "AMPlify-master/data/AMPlify_AMP_test_common.fa",
    "AMPlify-master/data/AMPlify_non_AMP_train_balanced.fa",
    "AMPlify-master/data/AMPlify_non_AMP_test_balanced.fa",
    "amPEPpy-master/training_data/M_model_train_AMP_sequence.numbered.fasta",
    "amPEPpy-master/training_data/M_model_train_nonAMP_sequence.numbered.proplen.subsample.fasta",
    "Antimicrobial-Peptides-master/data/grampa.csv",
    "Antimicrobial-Peptides-master/Hemolysis/Cleaned_hemolytic_data.csv",
)


def write_source_manifest(data_dir, work_dir):
    """Validate all expected source inputs and record exact byte-level hashes."""
    data_dir = Path(data_dir).expanduser().resolve()
    work_dir = Path(work_dir).expanduser().resolve()
    missing = [rel for rel in REQUIRED_SOURCE_FILES if not (data_dir / rel).is_file()]
    if missing:
        details = "\n".join(f"  - {rel}" for rel in missing)
        raise FileNotFoundError(
            "Required PACE source files are missing under "
            f"{data_dir}:\n{details}\n"
            "Download/extract the source repositories as documented in RUN_ORDER.md."
        )
    rows = []
    for rel in REQUIRED_SOURCE_FILES:
        path = data_dir / rel
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        rows.append({"relative_path": rel, "bytes": path.stat().st_size, "sha256": digest})
    work_dir.mkdir(parents=True, exist_ok=True)
    manifest = work_dir / "source_input_manifest.csv"
    with manifest.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["relative_path", "bytes", "sha256"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Validated {len(rows)} required source files; manifest: {manifest}")
    return manifest


if __name__ == "__main__":
    from paths import DATA_DIR, WORK_DIR
    write_source_manifest(DATA_DIR, WORK_DIR)
