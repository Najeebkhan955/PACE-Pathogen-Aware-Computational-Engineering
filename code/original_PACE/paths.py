"""Portable paths for the original PACE workflow.

Override defaults with PACE_DATA_DIR, PACE_WORK_DIR and PACE_FIGURE_DIR.
Input source archives are intentionally kept outside the tracked repository.
"""
import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.environ.get("PACE_DATA_DIR", REPO_ROOT / "data" / "raw")).expanduser().resolve()
WORK_DIR = Path(os.environ.get("PACE_WORK_DIR", REPO_ROOT / "work")).expanduser().resolve()
FIGURE_DIR = Path(os.environ.get("PACE_FIGURE_DIR", REPO_ROOT / "results" / "figures")).expanduser().resolve()

for _directory in (WORK_DIR, FIGURE_DIR):
    _directory.mkdir(parents=True, exist_ok=True)

# Backward-compatible string aliases used by the historical scripts.
D = str(DATA_DIR) + os.sep
W = str(WORK_DIR) + os.sep
FIG = str(FIGURE_DIR) + os.sep
