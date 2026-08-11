"""Unit test untuk scanner codebase."""

from pathlib import Path

import pytest

from specdrift.scanner import scan_codebase


def test_scan_codebase_membaca_berkas_python(jalur_sample_repo: Path) -> None:
    """Scanner harus membaca berkas .py di sample repo."""
    snapshot = scan_codebase(jalur_sample_repo)

    jalur_berkas = {b.jalur_relatif for b in snapshot.berkas}
    assert "auth/session.py" in jalur_berkas
    assert "api/routes.py" in jalur_berkas


def test_scan_codebase_indeks_kata_kunci(jalur_sample_repo: Path) -> None:
    """Indeks kata harus memetakan keyword ke path berkas."""
    snapshot = scan_codebase(jalur_sample_repo)

    assert "session" in snapshot.indeks_kata
    assert any("auth/session.py" in p for p in snapshot.indeks_kata["session"])


def test_scan_codebase_deteksi_berkas_test(jalur_sample_repo: Path) -> None:
    """Scanner mengidentifikasi berkas test."""
    snapshot = scan_codebase(jalur_sample_repo)

    assert "tests/test_auth.py" in snapshot.berkas_test


def test_scan_codebase_skip_direktori_terlarang(tmp_path: Path) -> None:
    """Direktori __pycache__ dan .git dilewati."""
    (tmp_path / "app.py").write_text("jwt = True", encoding="utf-8")
    (tmp_path / "__pycache__").mkdir()
    (tmp_path / "__pycache__" / "cache.pyc").write_bytes(b"\x00")

    snapshot = scan_codebase(tmp_path)

    assert len(snapshot.berkas) == 1
    assert snapshot.berkas[0].jalur_relatif == "app.py"


def test_scan_codebase_repo_tidak_ada(tmp_path: Path) -> None:
    """Path tidak ada harus raise FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        scan_codebase(tmp_path / "tidak-ada")
