"""Build the classifier feature matrices required by 02b_classify_one.py.

Run after 01_curate.py. The source CSVs must already exist in WORK_DIR.
This stage preserves the curated row order so feature rows remain aligned with
their labels and sequence records.
"""
import json
import numpy as np
import pandas as pd

from paths import WORK_DIR
from features import featurize_many, FEATURE_NAMES

SETS = ("train", "test", "external")


def main():
    summary = {"feature_count": len(FEATURE_NAMES), "sets": {}}
    for name in SETS:
        source = WORK_DIR / f"cls_{name}.csv"
        if not source.is_file():
            raise FileNotFoundError(
                f"Missing {source}. Run 01_curate.py successfully before this stage."
            )
        frame = pd.read_csv(source)
        required = {"sequence", "label"}
        missing = required.difference(frame.columns)
        if missing:
            raise ValueError(f"{source.name} is missing required columns: {sorted(missing)}")
        if frame.empty:
            raise ValueError(f"{source.name} contains no records.")
        if frame["sequence"].isna().any() or frame["label"].isna().any():
            raise ValueError(f"{source.name} contains missing sequence or label values.")
        labels = pd.to_numeric(frame["label"], errors="raise").to_numpy(dtype=np.int64)
        if not set(np.unique(labels)).issubset({0, 1}) or len(np.unique(labels)) != 2:
            raise ValueError(f"{source.name} must contain both binary classes 0 and 1.")
        sequences = frame["sequence"].astype(str).tolist()
        X = featurize_many(sequences)
        if X.ndim != 2 or X.shape != (len(frame), len(FEATURE_NAMES)):
            raise RuntimeError(
                f"Unexpected feature shape for {name}: {X.shape}; "
                f"expected {(len(frame), len(FEATURE_NAMES))}."
            )
        if not np.isfinite(X).all():
            raise ValueError(f"Non-finite feature values detected in {source.name}.")
        np.save(WORK_DIR / f"X{name[:2]}.npy" if name != "external" else WORK_DIR / "Xex.npy", X)
        np.save(WORK_DIR / f"y{name[:2]}.npy" if name != "external" else WORK_DIR / "yex.npy", labels)
        summary["sets"][name] = {
            "n": int(len(frame)),
            "positive": int(labels.sum()),
            "negative": int((labels == 0).sum()),
            "feature_shape": list(X.shape),
            "feature_file": f"X{'tr' if name == 'train' else 'te' if name == 'test' else 'ex'}.npy",
        }
    (WORK_DIR / "feature_matrix_manifest.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
