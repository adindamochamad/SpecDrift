"""Unit test untuk differ drift detection."""

from specdrift.differ import deteksi_drift, ekstrak_sinyal_negatif, _hitung_fidelity_score
from specdrift.models import Drift, Requirement
from specdrift.parser import parse_spesifikasi
from specdrift.scanner import scan_codebase


def test_ekstrak_sinyal_negatif_session() -> None:
    """Deteksi session-based sebagai sinyal terlarang."""
    teks = "Session-based authentication is NOT acceptable."
    sinyal = ekstrak_sinyal_negatif(teks)

    assert any("session" in s for s in sinyal)


def test_hitung_fidelity_tiga_critical() -> None:
    """Tiga drift critical → fidelity 61%."""
    drifts = [
        Drift("REQ-001", "critical", "", "", 0.9),
        Drift("REQ-002", "critical", "", "", 0.9),
        Drift("REQ-003", "critical", "", "", 0.9),
    ]
    assert _hitung_fidelity_score(drifts) == 61


def test_detect_jwt_vs_session_drift(jalur_sample_spec, jalur_sample_repo) -> None:
    """REQ-001: session auth terdeteksi sebagai pelanggaran JWT."""
    requirements = parse_spesifikasi(jalur_sample_spec)
    snapshot = scan_codebase(jalur_sample_repo)
    laporan = deteksi_drift(requirements, snapshot)

    drift_req001 = [d for d in laporan.drifts if d.requirement_id == "REQ-001"]
    assert len(drift_req001) == 1
    assert drift_req001[0].severity == "critical"
    assert "auth/session.py" in drift_req001[0].berkas_terkait


def test_detect_missing_rate_limit(jalur_sample_spec, jalur_sample_repo) -> None:
    """REQ-002: tidak ada rate limiting di codebase."""
    requirements = parse_spesifikasi(jalur_sample_spec)
    snapshot = scan_codebase(jalur_sample_repo)
    laporan = deteksi_drift(requirements, snapshot)

    drift_req002 = [d for d in laporan.drifts if d.requirement_id == "REQ-002"]
    assert len(drift_req002) == 1
    assert drift_req002[0].severity == "critical"


def test_detect_test_theater(jalur_sample_spec, jalur_sample_repo) -> None:
    """REQ-003: test theater terdeteksi di tests/test_auth.py."""
    requirements = parse_spesifikasi(jalur_sample_spec)
    snapshot = scan_codebase(jalur_sample_repo)
    laporan = deteksi_drift(requirements, snapshot)

    drift_req003 = [d for d in laporan.drifts if d.requirement_id == "REQ-003"]
    assert len(drift_req003) == 1
    assert "test_auth" in drift_req003[0].berkas_terkait[0] or any(
        "test_auth" in f for f in drift_req003[0].berkas_terkait
    )


def test_fidelity_score_konsisten(jalur_sample_spec, jalur_sample_repo) -> None:
    """Fidelity score sample repo harus 61%."""
    requirements = parse_spesifikasi(jalur_sample_spec)
    snapshot = scan_codebase(jalur_sample_repo)
    laporan = deteksi_drift(requirements, snapshot)

    assert laporan.fidelity_score == 61
    assert len(laporan.drifts) == 3
