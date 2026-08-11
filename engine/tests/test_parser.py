"""Unit test untuk parser spesifikasi."""

from pathlib import Path

import pytest

from specdrift.exceptions import SpecKosongError
from specdrift.parser import ekstrak_kata_kunci, parse_spesifikasi, tentukan_severity


def test_parse_sample_spec_empat_requirement(jalur_sample_spec: Path) -> None:
    """Sample spec harus menghasilkan 4 requirement dengan ID REQ-001 s/d REQ-004."""
    hasil = parse_spesifikasi(jalur_sample_spec)

    assert len(hasil) == 4
    assert [r.id for r in hasil] == ["REQ-001", "REQ-002", "REQ-003", "REQ-004"]


def test_parse_mendeteksi_kata_modal(jalur_sample_spec: Path) -> None:
    """Semua requirement sample mengandung MUST — severity critical."""
    hasil = parse_spesifikasi(jalur_sample_spec)

    for req in hasil:
        assert "MUST" in req.teks.upper()
        assert req.severity_default == "critical"


def test_parse_ekstrak_kata_kunci_teknis(jalur_sample_spec: Path) -> None:
    """Parser mengekstrak kata kunci teknis dari requirement."""
    hasil = parse_spesifikasi(jalur_sample_spec)
    req_auth = hasil[0]

    assert "JWT" in req_auth.kata_kunci
    assert any("session" in k for k in req_auth.kata_kunci)
    assert any("refresh" in k for k in req_auth.kata_kunci)

    req_rate = hasil[1]
    assert any("rate limit" in k for k in req_rate.kata_kunci)
    assert "429" in req_rate.kata_kunci

    req_password = hasil[2]
    assert "bcrypt" in req_password.kata_kunci
    assert "12" in req_password.kata_kunci


def test_parse_file_kosong(tmp_path: Path) -> None:
    """File kosong harus raise SpecKosongError dengan pesan jelas."""
    jalur = tmp_path / "kosong.md"
    jalur.write_text("", encoding="utf-8")

    with pytest.raises(SpecKosongError, match="kosong"):
        parse_spesifikasi(jalur)


def test_parse_file_hanya_whitespace(tmp_path: Path) -> None:
    """File hanya whitespace dianggap kosong."""
    jalur = tmp_path / "spasi.md"
    jalur.write_text("   \n\n  \t  ", encoding="utf-8")

    with pytest.raises(SpecKosongError):
        parse_spesifikasi(jalur)


def test_parse_tanpa_req_id_fallback(tmp_path: Path) -> None:
    """Tanpa pola REQ-XXX, parser fallback ke heading ## biasa."""
    jalur = tmp_path / "fallback.md"
    jalur.write_text(
        """# Dokumen

## Login Feature

Users MUST authenticate via OAuth.

## Logout Feature

Sessions MUST be invalidated on logout.
""",
        encoding="utf-8",
    )

    hasil = parse_spesifikasi(jalur)

    assert len(hasil) == 2
    assert hasil[0].id == "REQ-001"
    assert "Login Feature" in hasil[0].teks
    assert hasil[1].id == "REQ-002"


def test_parse_req_eng_format(tmp_path: Path) -> None:
    """Format REQ-ENG-XXX dari MVP spec juga didukung."""
    jalur = tmp_path / "mvp.md"
    jalur.write_text(
        """## REQ-ENG-001: Spec Parser

The engine MUST parse markdown specification files.
""",
        encoding="utf-8",
    )

    hasil = parse_spesifikasi(jalur)

    assert len(hasil) == 1
    assert hasil[0].id == "REQ-ENG-001"
    assert "parse markdown" in hasil[0].teks.lower()


def test_tentukan_severity_prohibited() -> None:
    """PROHIBITED dan NOT acceptable → critical."""
    assert tentukan_severity("Plaintext storage is prohibited.") == "critical"
    assert tentukan_severity("Session auth is NOT acceptable.") == "critical"


def test_tentukan_severity_warning() -> None:
    """Tanpa kata modal kuat → warning."""
    assert tentukan_severity("The UI should be responsive.") == "warning"


def test_ekstrak_kata_kunci_akronim() -> None:
    """Ekstraksi mendeteksi akronim dan frasa teknis."""
    teks = "Implement JWT with refresh tokens and HTTP status 429 for rate limiting."
    kata_kunci = ekstrak_kata_kunci(teks)

    assert "JWT" in kata_kunci
    assert "HTTP" in kata_kunci
    assert "429" in kata_kunci
    assert any("refresh" in k for k in kata_kunci)
    assert any("rate limit" in k for k in kata_kunci)
