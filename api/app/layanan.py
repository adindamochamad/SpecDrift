"""Logika bisnis API — orkestrasi engine + serialisasi."""

from __future__ import annotations

import time
from pathlib import Path

from specdrift.analyze import analisis_repo
from specdrift.models import DriftReport

from app.schemas import DriftResponse, LaporanAnalisisResponse


def laporan_ke_response(laporan: DriftReport, durasi_ms: int) -> LaporanAnalisisResponse:
    """Konversi DriftReport engine ke skema response API."""
    return LaporanAnalisisResponse(
        fidelity_score=laporan.fidelity_score,
        requirements_checked=laporan.requirements_checked,
        requirements_matched=laporan.requirements_matched,
        metode=laporan.metode,
        duration_ms=durasi_ms,
        drifts=[
            DriftResponse(
                requirement_id=drift.requirement_id,
                severity=drift.severity,
                spec_mengatakan=drift.spec_mengatakan,
                kode_menunjukkan=drift.kode_menunjukkan,
                confidence=drift.confidence,
                berkas_terkait=drift.berkas_terkait,
            )
            for drift in laporan.drifts
        ],
    )


def jalankan_analisis(jalur_spec: Path, jalur_repo: Path) -> LaporanAnalisisResponse:
    """Jalankan analisis dan ukur durasi eksekusi."""
    waktu_mulai = time.perf_counter()
    laporan = analisis_repo(jalur_spec, jalur_repo)
    durasi_ms = int((time.perf_counter() - waktu_mulai) * 1000)
    return laporan_ke_response(laporan, durasi_ms)
