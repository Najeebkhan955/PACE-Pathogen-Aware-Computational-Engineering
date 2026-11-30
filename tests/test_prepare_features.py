"""Synthetic smoke test for classifier feature preparation.

Uses temporary CSV inputs only; no research data or model fitting is performed.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

SCRIPT = Path(__file__).resolve().parents[1] / "code" / "original_PACE" / "prepare_features.py"

class FeaturePreparationSmokeTest(unittest.TestCase):
    def test_all_three_splits_are_written_and_aligned(self):
        # Valid amino-acid sequences with varied compositions.
        examples = {
            "train": (["GIGKFLHSAKKFGKAFVGEIMNS", "FVNQHLCGSHLVEALYLVCGERGFFYTPKA"], [1, 0]),
            "test": (["LLGDFFRKSKEKIGKEFKRIVQRIKDFLRNLVPRTES", "ACDEFGHIKLMNPQRSTVWY"], [1, 0]),
            "external": (["KWKVFKKIEKMGRNIRNGIVKAGPAIAVLGEAKAL", "MKWVTFISLLFLFSSAYS"], [1, 0]),
        }
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "work"
            work.mkdir()
            for split, (sequences, labels) in examples.items():
                pd.DataFrame({"sequence": sequences, "label": labels}).to_csv(
                    work / f"cls_{split}.csv", index=False
                )
            env = os.environ.copy()
            env["PACE_WORK_DIR"] = str(work)
            subprocess.run([sys.executable, str(SCRIPT)], check=True, env=env)
            for split, xname, yname in [
                ("train", "Xtr.npy", "ytr.npy"),
                ("test", "Xte.npy", "yte.npy"),
                ("external", "Xex.npy", "yex.npy"),
            ]:
                X = np.load(work / xname)
                y = np.load(work / yname)
                self.assertEqual(X.shape[0], len(examples[split][0]))
                self.assertEqual(X.shape[1], 90)
                self.assertEqual(y.tolist(), examples[split][1])
                self.assertTrue(np.isfinite(X).all())
            manifest = json.loads((work / "feature_matrix_manifest.json").read_text())
            self.assertEqual(set(manifest["sets"]), {"train", "test", "external"})

if __name__ == "__main__":
    unittest.main()
