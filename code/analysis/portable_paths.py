"""Portable path resolution for PACE analysis utilities.

Set PACE_DATA_ROOT to the directory containing the original PACE inputs and
phase output folders. If unset, the repository root is detected from this
module's caller path. Output folder names remain defined by each analysis.
"""
from __future__ import annotations

import os
from pathlib import Path


def resolve_data_root(script_file: str | Path) -> Path:
    """Resolve the PACE data root without depending on the current directory."""
    configured = os.environ.get("PACE_DATA_ROOT")
    if configured:
        root = Path(configured).expanduser().resolve()
        if not root.is_dir():
            raise NotADirectoryError(
                f"PACE_DATA_ROOT is set to {root}, but that directory does not exist. "
                "Set PACE_DATA_ROOT to the directory containing the PACE input archives "
                "and phase output folders."
            )
        return root

    script = Path(script_file).expanduser().resolve()
    for candidate in script.parents:
        if (candidate / "MASTER_MANIFEST_SHA256.csv").is_file():
            return candidate

    raise RuntimeError(
        f"Could not locate the PACE repository root from {script}. "
        "Set PACE_DATA_ROOT to the directory containing the PACE input archives "
        "and phase output folders."
    )
