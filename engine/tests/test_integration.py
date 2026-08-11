"""Integration test — analisis end-to-end vs golden report."""

import json
from pathlib import Path

from specdrift.analyze import analisis_repo


def _normalisasi_laporan(data: dict) -> dict:
    """Normalisasi laporan untuk perbandingan (abaikan teks panjang yang bisa berubah)."""
    return {
        "fidelity_score": data["fidelity_score"],
        "requirements_checked": data["requirements_checked"],
        "metode": data["metode"],
        "drift_ids": sorted(d["requirement_id"] for d in data["drifts"]),
        "drift_severities": sorted(d["severity"] for d in data["drifts"]),
        "drift_files": sorted(
            tuple(d["berkas_terkait"]) for d in data["drifts"]
        ),
    }


def test_analyze_naive_agent_repo_matches_golden(
    jalur_sample_spec: Path,
    jalur_sample_repo: Path,
    jalur_golden_report: Path,
) -> None:
    """Analisis naive-agent-repo harus cocok dengan golden report."""
    laporan = analisis_repo(jalur_sample_spec, jalur_sample_repo)

    hasil = {
        "fidelity_score": laporan.fidelity_score,
        "requirements_checked": laporan.requirements_checked,
        "requirements_matched": laporan.requirements_matched,
        "metode": laporan.metode,
        "drifts": [
            {
                "requirement_id": d.requirement_id,
                "severity": d.severity,
                "spec_mengatakan": d.spec_mengatakan,
                "kode_menunjukkan": d.kode_menunjukkan,
                "confidence": d.confidence,
                "berkas_terkait": d.berkas_terkait,
            }
            for d in laporan.drifts
        ],
    }

    golden = json.loads(jalur_golden_report.read_text(encoding="utf-8"))

    # Perbandingan struktural utama
    assert _normalisasi_laporan(hasil) == _normalisasi_laporan(golden)

    # Perbandingan detail drift per requirement
    assert hasil["fidelity_score"] == golden["fidelity_score"]
    assert len(hasil["drifts"]) == len(golden["drifts"])

    for drift_hasil, drift_golden in zip(
        sorted(hasil["drifts"], key=lambda d: d["requirement_id"]),
        sorted(golden["drifts"], key=lambda d: d["requirement_id"]),
    ):
        assert drift_hasil["requirement_id"] == drift_golden["requirement_id"]
        assert drift_hasil["severity"] == drift_golden["severity"]
        assert drift_hasil["berkas_terkait"] == drift_golden["berkas_terkait"]
