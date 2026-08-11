"""Fixture pytest untuk engine SpecDrift."""

from pathlib import Path

import pytest

ROOT_PROYEK = Path(__file__).resolve().parents[2]
SAMPLE_SPEC = ROOT_PROYEK / "samples" / "approved-spec" / "requirements.md"


@pytest.fixture
def jalur_sample_spec() -> Path:
    """Path ke sample spec yang disetujui."""
    return SAMPLE_SPEC
