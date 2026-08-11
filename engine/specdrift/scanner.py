"""Scanner codebase — walk direktori dan bangun indeks kata kunci."""

from __future__ import annotations

import re
from pathlib import Path

from specdrift.models import BerkasCode, CodebaseSnapshot

# Direktori yang dilewati saat scan
DIREKTORI_DILEWATI = frozenset({".git", "node_modules", "__pycache__", ".venv", "venv"})

# Ekstensi berkas teks yang dibaca
EKSTENSI_TEKS = frozenset(
    {".py", ".js", ".ts", ".tsx", ".php", ".md", ".json", ".yaml", ".yml"}
)

# Frasa teknis yang diindeks secara eksplisit (selain token tunggal)
FRASA_TEKNIS = [
    r"rate\s+limit(?:ing)?",
    r"refresh\s+tokens?",
    r"access\s+tokens?",
    r"session[- ]based",
    r"password\s+hash(?:ing)?",
    r"input\s+validation",
    r"sql\s+injection",
    r"assert\s+true",
    r"cost\s+factor",
    r"http\s+status\s+429",
    r"plaintext",
    r"bcrypt",
    r"jwt",
    r"authentication",
    r"sanitized?",
]


def scan_codebase(jalur: str | Path) -> CodebaseSnapshot:
    """
    Scan repositori dan bangun snapshot dengan indeks kata kunci.

    Raises:
        FileNotFoundError: Jika path tidak ada.
        NotADirectoryError: Jika path bukan direktori.
    """
    akar = Path(jalur).resolve()
    if not akar.exists():
        raise FileNotFoundError(f"Repositori tidak ditemukan: {akar}")
    if not akar.is_dir():
        raise NotADirectoryError(f"Path bukan direktori: {akar}")

    daftar_berkas: list[BerkasCode] = []
    daftar_test: list[str] = []
    potongan_teks: list[str] = []

    for path_berkas in sorted(akar.rglob("*")):
        if not _harus_dibaca(path_berkas, akar):
            continue

        try:
            isi = path_berkas.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue

        jalur_relatif = path_berkas.relative_to(akar).as_posix()
        apakah_test = _adalah_berkas_test(jalur_relatif)
        berkas = BerkasCode(
            jalur_relatif=jalur_relatif,
            isi=isi,
            apakah_test=apakah_test,
        )
        daftar_berkas.append(berkas)
        potongan_teks.append(isi)

        if apakah_test:
            daftar_test.append(jalur_relatif)

    teks_gabungan = "\n".join(potongan_teks).lower()
    indeks = _bangun_indeks_kata(daftar_berkas)

    return CodebaseSnapshot(
        berkas=daftar_berkas,
        indeks_kata=indeks,
        berkas_test=daftar_test,
        teks_gabungan=teks_gabungan,
    )


def _harus_dibaca(path: Path, akar: Path) -> bool:
    """Tentukan apakah berkas harus dibaca (skip symlink luar, direktori terlarang)."""
    if not path.is_file():
        return False

    if path.suffix.lower() not in EKSTENSI_TEKS:
        return False

    # Jangan ikuti symlink yang menunjuk keluar akar repo
    if path.is_symlink():
        try:
            path.resolve().relative_to(akar)
        except ValueError:
            return False

    for bagian in path.relative_to(akar).parts:
        if bagian in DIREKTORI_DILEWATI:
            return False

    return True


def _adalah_berkas_test(jalur_relatif: str) -> bool:
    """Deteksi berkas test dari pola path."""
    jalur_bawah = jalur_relatif.lower()
    nama_berkas = Path(jalur_relatif).name.lower()

    if "/tests/" in f"/{jalur_bawah}/" or jalur_bawah.startswith("tests/"):
        return True
    if nama_berkas.startswith("test_"):
        return True
    if "_test." in nama_berkas:
        return True

    return False


def _bangun_indeks_kata(daftar_berkas: list[BerkasCode]) -> dict[str, list[str]]:
    """Bangun peta kata/frasa → daftar path berkas."""
    indeks: dict[str, set[str]] = {}

    for berkas in daftar_berkas:
        isi_bawah = berkas.isi.lower()

        # Token alfanumerik tunggal
        for token in re.findall(r"[a-z0-9_]+", isi_bawah):
            if len(token) >= 2:
                indeks.setdefault(token, set()).add(berkas.jalur_relatif)

        # Frasa teknis multi-kata
        for pola in FRASA_TEKNIS:
            for cocok in re.finditer(pola, isi_bawah, re.IGNORECASE):
                frasa = re.sub(r"\s+", " ", cocok.group().lower())
                indeks.setdefault(frasa, set()).add(berkas.jalur_relatif)

        # Angka signifikan (status code, cost factor)
        for cocok in re.finditer(r"\b\d{2,3}\b", isi_bawah):
            indeks.setdefault(cocok.group(), set()).add(berkas.jalur_relatif)

    return {kata: sorted(path_set) for kata, path_set in sorted(indeks.items())}


def cari_kata_di_indeks(
    indeks: dict[str, list[str]],
    kata: str,
) -> list[str]:
    """Cari path berkas yang mengandung kata/frasa di indeks."""
    kata_normal = kata.lower().strip()
    if not kata_normal:
        return []

    # Coba exact match dulu
    if kata_normal in indeks:
        return indeks[kata_normal]

    # Coba tanpa spasi untuk akronim
    kata_tanpa_spasi = kata_normal.replace(" ", "")
    if kata_tanpa_spasi in indeks:
        return indeks[kata_tanpa_spasi]

    return []
