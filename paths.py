"""Portable path resolution for the NMC pouch-cell digital-twin notebooks.

The repository uses a flat layout (notebooks and processed CSVs at the root).
This helper resolves the repository root regardless of where the kernel starts,
so the original hard-coded Windows paths are no longer needed.

Usage inside a notebook:

    from paths import DATA_DIR, RESULTS_DIR, FIGURE_DIR
"""
from pathlib import Path

# Repository root = folder containing this file
ROOT = Path(__file__).resolve().parent

# Processed CSV lookup tables live at the repository root (flat layout).
# (Falls back to data/processed/ if you later reorganise into subfolders.)
RESULTS_DIR = ROOT / "data" / "processed"
if not RESULTS_DIR.exists():
    RESULTS_DIR = ROOT

# Raw Neware .xlsx exports — not included; available from the authors on
# reasonable request. Place them here to re-run the upstream stages.
DATA_DIR = ROOT / "data" / "raw"

# Figures are (re)generated here.
FIGURE_DIR = ROOT / "figures"
FIGURE_DIR.mkdir(parents=True, exist_ok=True)
