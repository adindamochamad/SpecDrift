"""Orkestrasi analisis — parser + scanner + differ."""

from __future__ import annotations

from pathlib import Path

from specdrift.differ import deteksi_drift
from specdrift.models import DriftReport
from specdrift.parser import parse_spesifikasi
from specdrift.scanner import scan_codebase


def analisis_repo(
    jalur_spec: str | Path,
    jalur_repo: str | Path,
    mode_analisis: str = "default",
) -> DriftReport:
    """Jalankan analisis lengkap: parse spec → scan repo → deteksi drift."""
    requirements = parse_spesifikasi(jalur_spec)
    snapshot = scan_codebase(jalur_repo)
    return deteksi_drift(requirements, snapshot, mode_analisis=mode_analisis)
