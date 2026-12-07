"""Contract tests for the PACE 90-descriptor representation."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code" / "original_PACE"))
import features


def test_feature_family_counts_and_order_are_90d():
    assert len(features.GLOBAL_NAMES) == 28
    assert len(features.AA) == 20
    assert len(features.CTD_NAMES) == 42
    assert len(features.FEATURE_NAMES) == 90
    assert features.FEATURE_NAMES[:28] == features.GLOBAL_NAMES
    assert features.FEATURE_NAMES[28:48] == [f"AAC_{aa}" for aa in features.AA]
    assert features.FEATURE_NAMES[48:] == features.CTD_NAMES


def test_legacy_charge_identifier_keeps_pH74_implementation():
    sequence = "ACDEFGHIKLMNPQRSTVWY"
    index = features.FEATURE_NAMES.index("net_charge_pH7")
    vector = features.featurize(sequence)
    assert vector[index] == features.net_charge(sequence, pH=7.4)
    assert features.net_charge(sequence) == features.net_charge(sequence, pH=7.4)


def test_instability_like_is_adjacent_boman_difference_not_ii():
    sequence = "ARK"
    expected = np.mean(
        [
            abs(features.BOMAN["A"] - features.BOMAN["R"]),
            abs(features.BOMAN["R"] - features.BOMAN["K"]),
        ]
    )
    assert features.instability_like(sequence) == expected
    assert features.instability_like("A") == 0.0
