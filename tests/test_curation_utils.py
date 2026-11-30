"""Unit tests for transparent AMP/non-AMP sequence label curation."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code" / "original_PACE"))
from curation_utils import make_binary_frame


class BinaryCurationTests(unittest.TestCase):
    def test_conflicting_sequences_are_excluded_and_counted(self):
        audit = {}
        frame = make_binary_frame(
            ["AAAA", "AAAA", "CCCC", "GGGG"],
            ["TTTT", "CCCC", "TTTT"],
            "unit",
            audit,
        )
        self.assertEqual(set(frame.sequence), {"AAAA", "GGGG", "TTTT"})
        self.assertEqual(frame.set_index("sequence").label.to_dict(),
                         {"AAAA": 1, "GGGG": 1, "TTTT": 0})
        self.assertEqual(audit["unit_positive_unique"], 3)
        self.assertEqual(audit["unit_negative_unique"], 2)
        self.assertEqual(audit["unit_conflicting_label_sequences_removed"], 1)
        self.assertEqual(audit["unit_records_after_conflict_filter"], 3)

    def test_raises_if_only_one_class_remains(self):
        with self.assertRaises(ValueError):
            make_binary_frame(["AAAA"], ["AAAA", "AAAA"], "unit", {})


if __name__ == "__main__":
    unittest.main()
