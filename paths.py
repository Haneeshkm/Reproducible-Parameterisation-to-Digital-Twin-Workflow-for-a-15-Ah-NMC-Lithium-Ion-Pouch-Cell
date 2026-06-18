"""Portable path resolution for the NMC pouch-cell digital-twin notebooks.

Usage inside a notebook (with paths.py at the repo root):

    import sys; sys.path.append("..")      # if the notebook lives in notebooks/
    from paths import DATA_DIR, RESULTS_DIR, FIGURE_DIR

This replaces the original hard-coded Windows paths (F:\\Academic Year ...).
"""
from pathlib import Path

# Repo root = the folder containing this file
ROOT = Path(__file__).resolve().parent

RESULTS_DIR = ROOT / "data" / "processed"
if not RESULTS_DIR.exists():          # fall back to a flat layout
    RESULTS_DIR = ROOT

DATA_DIR = ROOT / "data" / "raw"       # raw Neware .xlsx (available on request)
FIGURE_DIR = ROOT / "figures"
FIGURE_DIR.mkdir(parents=True, exist_ok=True)
