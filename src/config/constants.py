"""
Application-wide constants.

This module contains values that are true constants and should not be
configured through environment variables.
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"

RAW_DATA_DIR = DATA_DIR / "raw_documents"

PROCESSED_DATA_DIR = DATA_DIR / "processed"

EVALUATION_DATA_DIR = DATA_DIR / "evaluation"

RESULTS_DIR = PROJECT_ROOT / "results"

DOCS_DIR = PROJECT_ROOT / "docs"

TESTS_DIR = PROJECT_ROOT / "tests"