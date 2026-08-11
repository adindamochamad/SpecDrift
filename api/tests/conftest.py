"""Fixture pytest untuk API SpecDrift."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import aplikasi

ROOT_PROYEK = Path(__file__).resolve().parents[2]
GOLDEN_REPORT = ROOT_PROYEK / "samples" / "golden-report.json"


@pytest.fixture
def klien_api() -> TestClient:
    """TestClient FastAPI."""
    return TestClient(aplikasi)


@pytest.fixture
def jalur_golden_report() -> Path:
    """Path ke golden report JSON."""
    return GOLDEN_REPORT


@pytest.fixture
def data_golden(jalur_golden_report: Path) -> dict:
    """Muat golden report sebagai dict."""
    return json.loads(jalur_golden_report.read_text(encoding="utf-8"))
