"""Tests for source-input preflight and provenance manifest generation."""
import csv
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code" / "original_PACE"))
from source_manifest import REQUIRED_SOURCE_FILES, write_source_manifest


class SourceManifestTests(unittest.TestCase):
    def test_missing_inputs_are_reported_together(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(FileNotFoundError) as ctx:
                write_source_manifest(root / "raw", root / "work")
            for rel in REQUIRED_SOURCE_FILES:
                self.assertIn(rel, str(ctx.exception))

    def test_manifest_records_exact_bytes_and_sha256(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = root / "raw"
            work = root / "work"
            payloads = {}
            for i, rel in enumerate(REQUIRED_SOURCE_FILES):
                payload = f"synthetic-source-{i}\n".encode()
                path = data / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(payload)
                payloads[rel] = payload
            manifest = write_source_manifest(data, work)
            with manifest.open(newline="", encoding="utf-8") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), len(REQUIRED_SOURCE_FILES))
            for row in rows:
                payload = payloads[row["relative_path"]]
                self.assertEqual(int(row["bytes"]), len(payload))
                self.assertEqual(row["sha256"], hashlib.sha256(payload).hexdigest())


if __name__ == "__main__":
    unittest.main()
