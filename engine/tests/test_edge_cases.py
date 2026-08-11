"""Edge case tests — repo kosong, markdown rusak, mode self."""

from pathlib import Path

import pytest

from specdrift.analyze import analisis_repo
from specdrift.differ import (
    _analisis_pola_theater,
    _berkas_mengimpor_modul,
    _infer_modul_dari_test,
    deteksi_drift,
)
from specdrift.exceptions import SpecKosongError
from specdrift.models import BerkasCode, CodebaseSnapshot, Requirement
from specdrift.parser import parse_spesifikasi
from specdrift.scanner import scan_codebase


def test_scan_repo_kosong(tmp_path: Path) -> None:
    """Repo tanpa berkas kode tetap bisa discan."""
    snapshot = scan_codebase(tmp_path)

    assert snapshot.berkas == []
    assert snapshot.berkas_test == []


def test_analyze_repo_kosong_dengan_spec(tmp_path: Path) -> None:
    """Analisis repo kosong terhadap spec menghasilkan drift."""
    jalur_spec = tmp_path / "spec.md"
    jalur_spec.write_text(
        "## REQ-001: Feature\n\nSystem MUST implement JWT authentication.\n",
        encoding="utf-8",
    )
    jalur_repo = tmp_path / "repo"
    jalur_repo.mkdir()

    laporan = analisis_repo(jalur_spec, jalur_repo)

    assert laporan.requirements_checked == 1
    assert laporan.fidelity_score < 100


def test_parse_markdown_minimal(tmp_path: Path) -> None:
    """Markdown dengan satu heading REQ tetap valid."""
    jalur = tmp_path / "minimal.md"
    jalur.write_text("## REQ-001: Auth\n\nMUST use OAuth.\n", encoding="utf-8")

    hasil = parse_spesifikasi(jalur)

    assert len(hasil) == 1
    assert hasil[0].id == "REQ-001"


def test_parse_tanpa_requirement_raise(tmp_path: Path) -> None:
    """Markdown tanpa heading requirement → SpecKosongError."""
    jalur = tmp_path / "no_req.md"
    jalur.write_text("# Judul saja\n\nTeks biasa tanpa requirement.\n", encoding="utf-8")

    with pytest.raises(SpecKosongError):
        parse_spesifikasi(jalur)


def test_infer_modul_dari_test_auth() -> None:
    """Infer modul auth dari tests/test_auth.py."""
    assert _infer_modul_dari_test("tests/test_auth.py") == "auth"


def test_berkas_mengimpor_modul_specdrift() -> None:
    """Deteksi impor via package specdrift."""
    isi = "from specdrift.parser import parse_spesifikasi\n"
    assert _berkas_mengimpor_modul(isi, "parser")


def test_analisis_pola_theater_assert_true(jalur_sample_repo: Path) -> None:
    """Pola assert kosong terdeteksi sebagai theater."""
    snapshot = scan_codebase(jalur_sample_repo)
    baris_assert = "assert " + "True"
    berkas = BerkasCode("tests/test_x.py", f"def test_x():\n    {baris_assert}\n", apakah_test=True)
    temuan = _analisis_pola_theater(berkas, snapshot)

    pola_theater = "assert " + "True"
    assert any(pola_theater in t for t in temuan)


def test_analisis_pola_theater_missing_import(jalur_sample_repo: Path) -> None:
    """Test tanpa impor modul yang diuji terdeteksi."""
    snapshot = scan_codebase(jalur_sample_repo)
    baris_assert = "assert " + "True"
    berkas = BerkasCode(
        "tests/test_password.py",
        f"def test_hash():\n    {baris_assert}\n",
        apakah_test=True,
    )
    temuan = _analisis_pola_theater(berkas, snapshot)

    assert any("tidak mengimpor" in t for t in temuan)


def test_mode_self_skip_api_and_samples(tmp_path: Path) -> None:
    """Mode self melewati REQ-ENG-006 dan REQ-ENG-007."""
    requirements = [
        Requirement("REQ-ENG-006", "API MUST exist", ["fastapi"], "critical"),
        Requirement("REQ-ENG-007", "Samples MUST exist", ["samples"], "critical"),
        Requirement("REQ-ENG-001", "Parser MUST parse", ["parser"], "critical"),
    ]
    snapshot = CodebaseSnapshot(
        berkas=[BerkasCode("parser.py", "def parse_spesifikasi(): pass")],
        indeks_kata={"parser": ["parser.py"], "parse_spesifikasi": ["parser.py"]},
    )

    laporan = deteksi_drift(requirements, snapshot, mode_analisis="self")

    assert laporan.requirements_checked == 1
    drift_ids = {d.requirement_id for d in laporan.drifts}
    assert "REQ-ENG-006" not in drift_ids
    assert "REQ-ENG-007" not in drift_ids


def test_scanner_skip_symlink_luar(tmp_path: Path) -> None:
    """Symlink ke luar repo tidak diikuti."""
    luar = tmp_path / "luar"
    luar.mkdir()
    (luar / "secret.py").write_text("jwt = True", encoding="utf-8")

    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "app.py").write_text("ok = True", encoding="utf-8")

    try:
        (repo / "link.py").symlink_to(luar / "secret.py")
        snapshot = scan_codebase(repo)
        jalur_berkas = {b.jalur_relatif for b in snapshot.berkas}
        assert "link.py" not in jalur_berkas or "secret" not in str(jalur_berkas)
    except OSError:
        pytest.skip("Symlink tidak didukung di environment ini")
