"""Fixture pytest untuk engine SpecDrift."""

from pathlib import Path

import pytest

ROOT_PROYEK = Path(__file__).resolve().parents[2]
SAMPLE_SPEC = ROOT_PROYEK / "samples" / "approved-spec" / "requirements.md"
SAMPLE_REPO = ROOT_PROYEK / "samples" / "naive-agent-repo"
GOLDEN_REPORT = ROOT_PROYEK / "samples" / "golden-report.json"


@pytest.fixture
def jalur_sample_spec() -> Path:
    """Path ke sample spec yang disetujui."""
    return SAMPLE_SPEC


@pytest.fixture
def jalur_sample_repo() -> Path:
    """Path ke sample repo naive agent."""
    return SAMPLE_REPO


@pytest.fixture
def jalur_golden_report() -> Path:
    """Path ke golden report JSON."""
    return GOLDEN_REPORT
