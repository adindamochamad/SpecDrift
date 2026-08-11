"""Parser file spesifikasi markdown menjadi daftar requirement."""

from __future__ import annotations

import re
from pathlib import Path

from specdrift.exceptions import SpecKosongError
from specdrift.models import Requirement

# Header requirement: ## REQ-001: Judul atau ## REQ-ENG-001: Judul
POLA_HEADER_REQ = re.compile(
    r"^##\s+(REQ-[A-Z0-9-]+):\s*(.*)$",
    re.MULTILINE | re.IGNORECASE,
)

# Fallback: heading markdown biasa tanpa ID REQ-
POLA_HEADER_UMUM = re.compile(r"^##\s+(.+)$", re.MULTILINE)

# Kata kerja modal yang memengaruhi severity
KATA_MODAL_KRITIS = ("MUST", "SHALL", "REQUIRED", "PROHIBITED", "NOT acceptable")

# Pola frasa teknis multi-kata (urut panjang dulu agar tidak tertimpa substring)
POLA_FRASA_TEKNIS = [
    r"rate\s+limit(?:ing)?",
    r"refresh\s+tokens?",
    r"access\s+tokens?",
    r"session[- ]based",
    r"password\s+hash(?:ing)?",
    r"input\s+validation",
    r"sql\s+injection",
    r"cost\s+factor",
    r"plaintext",
    r"http\s+status\s+429",
    r"sanitized?",
    r"authentication",
]


def parse_spesifikasi(jalur: str | Path) -> list[Requirement]:
    """
  Parse file markdown spesifikasi menjadi daftar Requirement.

  Raises:
      SpecKosongError: Jika file kosong atau hanya berisi whitespace.
      FileNotFoundError: Jika path tidak ada.
  """
    path = Path(jalur)
    isi = path.read_text(encoding="utf-8")

    if not isi.strip():
        raise SpecKosongError(f"File spesifikasi kosong: {path}")

    blok = _pecah_blok_requirement(isi)
    if not blok:
        raise SpecKosongError(f"Tidak ada requirement ditemukan di: {path}")

    return [_buat_requirement(req_id, teks) for req_id, teks in blok]


def _pecah_blok_requirement(isi: str) -> list[tuple[str, str]]:
    """Pecah isi markdown menjadi pasangan (id, teks)."""
    cocokan_req = list(POLA_HEADER_REQ.finditer(isi))

    if cocokan_req:
        return _ekstrak_dari_cocokan(cocokan_req, isi)

    # Fallback: heading ## tanpa pola REQ-
    return _ekstrak_fallback_heading(isi)


def _ekstrak_dari_cocokan(
    cocokan: list[re.Match[str]],
    isi: str,
) -> list[tuple[str, str]]:
    """Ekstrak blok dari header ## REQ-XXX:."""
    hasil: list[tuple[str, str]] = []

    for indeks, match in enumerate(cocokan):
        req_id = match.group(1).upper()
        judul = match.group(2).strip()
        awal_isi = match.end()
        akhir_isi = cocokan[indeks + 1].start() if indeks + 1 < len(cocokan) else len(isi)
        badan = isi[awal_isi:akhir_isi].strip()

        teks_penuh = f"{judul}\n\n{badan}".strip() if badan else judul
        hasil.append((req_id, teks_penuh))

    return hasil


def _ekstrak_fallback_heading(isi: str) -> list[tuple[str, str]]:
    """Fallback: gunakan heading ## apa pun sebagai requirement."""
    cocokan = list(POLA_HEADER_UMUM.finditer(isi))
    if not cocokan:
        return []

    hasil: list[tuple[str, str]] = []
    for indeks, match in enumerate(cocokan):
        judul = match.group(1).strip()
        awal_isi = match.end()
        akhir_isi = cocokan[indeks + 1].start() if indeks + 1 < len(cocokan) else len(isi)
        badan = isi[awal_isi:akhir_isi].strip()
        teks_penuh = f"{judul}\n\n{badan}".strip() if badan else judul

        # ID sintetis dari nomor urut
        req_id = f"REQ-{indeks + 1:03d}"
        hasil.append((req_id, teks_penuh))

    return hasil


def _buat_requirement(req_id: str, teks: str) -> Requirement:
    """Bangun objek Requirement dari ID dan teks."""
    return Requirement(
        id=req_id,
        teks=teks,
        kata_kunci=ekstrak_kata_kunci(teks),
        severity_default=tentukan_severity(teks),
    )


def tentukan_severity(teks: str) -> str:
    """Tentukan severity default berdasarkan kata modal di teks."""
    teks_atas = teks.upper()
    if "NOT ACCEPTABLE" in teks.upper() or "PROHIBITED" in teks_atas:
        return "critical"
    if any(modal in teks_atas for modal in ("MUST", "SHALL", "REQUIRED")):
        return "critical"
    return "warning"


def ekstrak_kata_kunci(teks: str) -> list[str]:
    """Ekstrak kata kunci teknis dari teks requirement."""
    kata_kunci: set[str] = set()

    # Akronim huruf kapital (JWT, API, SQL, HTTP, IP)
    for cocok in re.finditer(r"\b[A-Z]{2,}\b", teks):
        kata_kunci.add(cocok.group())

    # Istilah mixed-case umum
    for cocok in re.finditer(r"\bbcrypt\b", teks, re.IGNORECASE):
        kata_kunci.add("bcrypt")

    # Frasa teknis multi-kata
    for pola in POLA_FRASA_TEKNIS:
        for cocok in re.finditer(pola, teks, re.IGNORECASE):
            frasa = re.sub(r"\s+", " ", cocok.group().lower())
            kata_kunci.add(frasa)

    # Angka signifikan: status code HTTP (3 digit) atau cost factor bcrypt
    for cocok in re.finditer(
        r"(?:status\s+)?(\d{3})\b|cost\s+factor\s+of\s+(\d+)",
        teks,
        re.IGNORECASE,
    ):
        angka = cocok.group(1) or cocok.group(2)
        if angka:
            kata_kunci.add(angka)

    # Istilah teknis umum dari MVP spec (bukan angka ambigu)
    for istilah in (
        "pytest",
        "click",
        "fastapi",
        "markdown",
        "openapi",
        "README",
        "MIT",
    ):
        if re.search(rf"\b{istilah}\b", teks, re.IGNORECASE):
            kata_kunci.add(istilah if istilah != "README" else "README")

    return sorted(kata_kunci, key=str.lower)
