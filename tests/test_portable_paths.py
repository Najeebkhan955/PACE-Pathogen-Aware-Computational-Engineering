from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code" / "analysis"))
from portable_paths import resolve_data_root


class PortableDataRootTests(unittest.TestCase):
    def test_explicit_environment_root_is_used(self):
        with tempfile.TemporaryDirectory() as temp:
            with patch.dict(os.environ, {"PACE_DATA_ROOT": temp}):
                self.assertEqual(resolve_data_root(__file__), Path(temp).resolve())

    def test_repository_root_is_discovered_from_script_location(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "MASTER_MANIFEST_SHA256.csv").write_text("path,bytes,sha256\n")
            script = root / "code" / "analysis" / "phase11" / "runner.py"
            script.parent.mkdir(parents=True)
            script.touch()
            with patch.dict(os.environ, {}, clear=True):
                self.assertEqual(resolve_data_root(script), root.resolve())

    def test_invalid_environment_root_has_actionable_error(self):
        with tempfile.TemporaryDirectory() as temp:
            missing = Path(temp) / "not-created"
            with patch.dict(os.environ, {"PACE_DATA_ROOT": str(missing)}):
                with self.assertRaisesRegex(NotADirectoryError, "PACE_DATA_ROOT"):
                    resolve_data_root(__file__)


if __name__ == "__main__":
    unittest.main()
