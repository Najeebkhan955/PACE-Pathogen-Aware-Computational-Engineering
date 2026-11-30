"""CLI preflight for original PACE source datasets."""
from paths import DATA_DIR, WORK_DIR
from source_manifest import write_source_manifest


if __name__ == "__main__":
    write_source_manifest(DATA_DIR, WORK_DIR)
