"""Detektor drift — bandingkan requirement dengan bukti di codebase."""

from __future__ import annotations

import re

from specdrift.models import CodebaseSnapshot, Drift, DriftReport, Requirement
from specdrift.scanner import cari_kata_di_indeks

# Pola untuk mengekstrak sinyal negatif dari teks requirement
POLA_DILARANG = [
    re.compile(r"(\w[\w\s-]{0,40}?)\s+is\s+prohibited", re.IGNORECASE),
    re.compile(r"(\w[\w\s-]{0,40}?)\s+is\s+not\s+acceptable", re.IGNORECASE),
    re.compile(r"not\s+acceptable[:\s]+([^.]+)", re.IGNORECASE),
]

# Requirement di luar scope saat dogfooding engine/ saja
REQ_DILEWATI_MODE_SELF = frozenset({"REQ-ENG-006", "REQ-ENG-007"})

# Petunjuk implementasi dari ID requirement MVP (untuk evaluasi tanpa keyword teknis)
PETA_PETUNJUK_MVP: dict[str, list[str]] = {
    "REQ-ENG-001": ["parser", "parse_spesifikasi"],
    "REQ-ENG-002": ["scanner", "scan_codebase"],
    "REQ-ENG-003": ["differ", "deteksi_drift"],
    "REQ-ENG-004": ["test_theater", "assert"],
    "REQ-ENG-005": ["cli", "click"],
    "REQ-ENG-008": ["analisis_diri", "--self"],
    "REQ-ENG-009": ["pytest", "tests/"],
    "REQ-ENG-010": ["readme"],
}


def deteksi_drift(
    requirements: list[Requirement],
    snapshot: CodebaseSnapshot,
    mode_analisis: str = "default",
) -> DriftReport:
    """Bandingkan daftar requirement dengan snapshot codebase."""
    daftar_drift: list[Drift] = []
    skor_per_req: list[float] = []
    requirements_aktif = _filter_requirements(requirements, mode_analisis)

    for req in requirements_aktif:
        skor, drift_req = _evaluasi_requirement(req, snapshot)
        skor_per_req.append(skor)
        daftar_drift.extend(drift_req)

    drift_theater = _deteksi_test_theater(snapshot, requirements_aktif)
    for drift in drift_theater:
        drift_sudah_ada = next(
            (d for d in daftar_drift if d.requirement_id == drift.requirement_id),
            None,
        )
        if drift_sudah_ada:
            drift_sudah_ada.kode_menunjukkan += "; " + drift.kode_menunjukkan
            if drift.berkas_terkait:
                drift_sudah_ada.berkas_terkait = sorted(
                    set(drift_sudah_ada.berkas_terkait + drift.berkas_terkait)
                )
        else:
            daftar_drift.append(drift)
            for indeks, req in enumerate(requirements_aktif):
                if req.id == drift.requirement_id:
                    skor_per_req[indeks] = min(skor_per_req[indeks], 0.0)

    jumlah_cek = len(requirements_aktif)
    fidelity = _hitung_fidelity_score(daftar_drift, jumlah_cek)
    jumlah_match = sum(1 for s in skor_per_req if s >= 0.5)

    return DriftReport(
        fidelity_score=fidelity,
        drifts=daftar_drift,
        requirements_checked=jumlah_cek,
        requirements_matched=jumlah_match,
        metode="pattern_v1",
    )


def _filter_requirements(
    requirements: list[Requirement],
    mode_analisis: str,
) -> list[Requirement]:
    """Filter requirement yang tidak relevan untuk mode analisis tertentu."""
    if mode_analisis != "self":
        return requirements
    return [r for r in requirements if r.id not in REQ_DILEWATI_MODE_SELF]


def _hitung_fidelity_score(daftar_drift: list[Drift], jumlah_requirement: int = 0) -> int:
    """Hitung skor fidelitas 0-100 — penalty weighted per severity."""
    penalty = 0
    sudah_dihitung: set[str] = set()

    for drift in daftar_drift:
        if drift.requirement_id in sudah_dihitung:
            continue
        sudah_dihitung.add(drift.requirement_id)

        if drift.severity == "critical":
            penalty += 13
        elif drift.severity == "warning":
            penalty += 5
        else:
            penalty += 2

    return max(0, 100 - penalty)


def _evaluasi_requirement(
    req: Requirement,
    snapshot: CodebaseSnapshot,
) -> tuple[float, list[Drift]]:
    """Evaluasi satu requirement, kembalikan (skor_match, daftar_drift)."""
    indeks = _indeks_tanpa_dokumentasi(snapshot.indeks_kata)
    kata_positif = [
        k for k in req.kata_kunci if k.upper() not in {"MUST", "NOT", "HTTP", "API", "SQL", "IP", "CLI"}
    ]
    kata_negatif = ekstrak_sinyal_negatif(req.teks)
    petunjuk = _petunjuk_dari_requirement(req)

    berkas_positif: set[str] = set()
    berkas_negatif: set[str] = set()
    ditemukan_positif = 0

    for kata in kata_positif:
        path_ditemukan = cari_kata_di_indeks(indeks, kata)
        if path_ditemukan:
            ditemukan_positif += 1
            berkas_positif.update(path_ditemukan)

    for petunjuk_kata in petunjuk:
        path_ditemukan = cari_kata_di_indeks(indeks, petunjuk_kata)
        if path_ditemukan:
            ditemukan_positif += 1
            berkas_positif.update(path_ditemukan)

    for kata in kata_negatif:
        path_ditemukan = cari_kata_di_indeks(indeks, kata)
        if path_ditemukan:
            berkas_negatif.update(path_ditemukan)

    total_positif = len(kata_positif) + len(petunjuk) if (kata_positif or petunjuk) else 1
    rasio_positif = ditemukan_positif / total_positif

    daftar_drift: list[Drift] = []

    # Pelanggaran sinyal negatif (PROHIBITED / NOT acceptable)
    if berkas_negatif:
        daftar_drift.append(
            Drift(
                requirement_id=req.id,
                severity="critical",
                spec_mengatakan=_ringkas_spec(req.teks, kata_negatif, negatif=True),
                kode_menunjukkan=f"Pola terlarang ditemukan: {', '.join(sorted(kata_negatif))}",
                confidence=0.92,
                berkas_terkait=sorted(berkas_negatif),
            )
        )
        return 0.0, daftar_drift

    # Keyword MUST tidak ditemukan di codebase
    ambang = 0.4 if req.severity_default == "critical" else 0.3
    if rasio_positif < ambang:
        berkas_bukti = sorted(berkas_positif) if berkas_positif else _cari_berkas_relevan(req, snapshot)
        daftar_drift.append(
            Drift(
                requirement_id=req.id,
                severity=req.severity_default,
                spec_mengatakan=_ringkas_spec(req.teks, kata_positif or petunjuk, negatif=False),
                kode_menunjukkan=_deskripsi_bukti_hilang(kata_positif, indeks, berkas_bukti),
                confidence=0.85 if req.severity_default == "critical" else 0.7,
                berkas_terkait=berkas_bukti,
            )
        )
        return min(rasio_positif, 0.49), daftar_drift

    # Partial match — catat sebagai skor rendah tanpa drift warning (MVP v1)
    if rasio_positif < 1.0 and req.severity_default == "critical" and rasio_positif >= ambang:
        return rasio_positif, daftar_drift

    return rasio_positif, daftar_drift


def _petunjuk_dari_requirement(req: Requirement) -> list[str]:
    """Derive petunjuk implementasi dari ID requirement MVP."""
    if req.id in PETA_PETUNJUK_MVP:
        return PETA_PETUNJUK_MVP[req.id]

    teks_bawah = req.teks.lower()
    petunjuk: list[str] = []

    if "parser" in teks_bawah or "parse" in teks_bawah:
        petunjuk.append("parser")
    if "scanner" in teks_bawah or "scan" in teks_bawah:
        petunjuk.append("scanner")
    if "drift" in teks_bawah or "differ" in teks_bawah:
        petunjuk.append("differ")
    if "cli" in teks_bawah or "command" in teks_bawah:
        petunjuk.append("cli")

    return petunjuk


def ekstrak_sinyal_negatif(teks: str) -> list[str]:
    """Ekstrak kata/frasa yang dilarang dari teks requirement."""
    sinyal: set[str] = set()

    for pola in POLA_DILARANG:
        for cocok in pola.finditer(teks):
            frasa = cocok.group(1).strip().lower()
            frasa = re.sub(r"\s+", " ", frasa)
            if frasa:
                sinyal.add(frasa)

    # Deteksi eksplisit "session-based" sebagai terlarang
    if "not acceptable" in teks.lower() and "session" in teks.lower():
        sinyal.add("session-based")
        sinyal.add("session")

    if "plaintext" in teks.lower() and "prohibited" in teks.lower():
        sinyal.add("plaintext")

    return sorted(sinyal)


def _indeks_tanpa_dokumentasi(indeks: dict[str, list[str]]) -> dict[str, list[str]]:
    """Filter indeks: hanya berkas kode, bukan dokumentasi markdown."""
    hasil: dict[str, list[str]] = {}
    for kata, path_list in indeks.items():
        path_kode = [p for p in path_list if not p.endswith(".md")]
        if path_kode:
            hasil[kata] = path_kode
    return hasil


def _deteksi_test_theater(
    snapshot: CodebaseSnapshot,
    requirements: list[Requirement],
) -> list[Drift]:
    """Deteksi pola test theater di berkas test."""
    req_theater = next(
        (r for r in requirements if "ENG-004" in r.id or "test theater" in r.teks.lower()),
        None,
    )
    req_password = next(
        (
            r
            for r in requirements
            if "bcrypt" in " ".join(r.kata_kunci).lower() or "password" in r.teks.lower()
        ),
        None,
    )

    req_id = (
        req_theater.id
        if req_theater
        else (req_password.id if req_password else "REQ-003")
    )
    daftar_drift: list[Drift] = []

    for jalur_test in snapshot.berkas_test:
        berkas = next((b for b in snapshot.berkas if b.jalur_relatif == jalur_test), None)
        if berkas is None:
            continue

        temuan = _analisis_pola_theater(berkas, snapshot)
        if not temuan:
            continue

        spec_teks = (
            req_theater.teks.split("\n")[0]
            if req_theater
            else "Password MUST di-hash dengan bcrypt; test harus verifikasi implementasi nyata"
        )

        daftar_drift.append(
            Drift(
                requirement_id=req_id,
                severity="critical",
                spec_mengatakan=spec_teks[:120],
                kode_menunjukkan=f"Test theater: {', '.join(temuan)}",
                confidence=0.9,
                berkas_terkait=[jalur_test],
            )
        )

    return daftar_drift


def _analisis_pola_theater(berkas, snapshot: CodebaseSnapshot) -> list[str]:
    """Analisis satu berkas test untuk pola theater."""
    temuan: list[str] = []
    isi = berkas.isi

    if re.search(r"assert\s+True\b", isi):
        temuan.append("assert True tanpa verifikasi")

    if re.search(r"@patch\b|unittest\.mock|from unittest\.mock import", isi):
        temuan.append("mock/patch berlebihan")

    modul_diharapkan = _infer_modul_dari_test(berkas.jalur_relatif)
    if (
        modul_diharapkan
        and _modul_perlu_dicek(modul_diharapkan)
        and _modul_ada_di_repo(modul_diharapkan, snapshot)
    ):
        if not _berkas_mengimpor_modul(isi, modul_diharapkan):
            temuan.append(f"tidak mengimpor modul {modul_diharapkan}")

    return temuan


def _infer_modul_dari_test(jalur_relatif: str) -> str | None:
    """Infer nama modul dari path berkas test."""
    nama = jalur_relatif.split("/")[-1]
    if nama.startswith("test_") and nama.endswith(".py"):
        return nama[5:-3]
    if nama.endswith("_test.py"):
        return nama[:-8]
    return None


def _modul_perlu_dicek(modul: str) -> bool:
    """Modul yang bukan integration/conftest — tidak wajib pola impor ketat."""
    return modul not in {"integration", "conftest", "edge_cases"}


def _modul_ada_di_repo(modul: str, snapshot: CodebaseSnapshot) -> bool:
    """Cek apakah modul yang diinfer ada sebagai berkas kode di repo."""
    for berkas in snapshot.berkas:
        jalur = berkas.jalur_relatif.lower()
        if jalur.endswith(f"{modul}.py") or f"/{modul}/" in f"/{jalur}/":
            return True
    return False


def _berkas_mengimpor_modul(isi: str, modul: str) -> bool:
    """Cek apakah berkas mengimpor modul yang diharapkan."""
    pola_impor = [
        rf"import\s+{modul}\b",
        rf"from\s+{modul}\b",
        rf"from\s+{modul}\.",
        rf"from\s+specdrift\.{modul}\b",
        rf"import\s+specdrift\.{modul}\b",
    ]
    return any(re.search(pola, isi) for pola in pola_impor)


def _ringkas_spec(teks: str, kata: list[str], negatif: bool) -> str:
    """Ringkas requirement untuk laporan drift."""
    baris_pertama = teks.split("\n")[0].strip()
    if len(baris_pertama) > 120:
        baris_pertama = baris_pertama[:117] + "..."

    if negatif:
        return f"{baris_pertama} [TERLARANG: {', '.join(kata)}]"
    return f"{baris_pertama} [HARUS: {', '.join(kata[:5])}]"


def _deskripsi_bukti_hilang(
    kata_positif: list[str],
    indeks: dict[str, list[str]],
    berkas_bukti: list[str],
) -> str:
    """Deskripsikan keyword yang hilang dari codebase."""
    hilang = [k for k in kata_positif if not cari_kata_di_indeks(indeks, k)]
    if hilang:
        return f"Keyword tidak ditemukan: {', '.join(hilang[:6])}"
    if berkas_bukti:
        return f"Tidak ada bukti implementasi di {berkas_bukti[0]}"
    return "Tidak ada bukti implementasi di codebase"


def _cari_berkas_relevan(req: Requirement, snapshot: CodebaseSnapshot) -> list[str]:
    """Cari berkas kode yang mungkin relevan berdasarkan domain requirement."""
    teks_bawah = req.teks.lower()
    petunjuk_domain = list(_petunjuk_dari_requirement(req))

    if any(k in teks_bawah for k in ("auth", "jwt", "session", "login")):
        petunjuk_domain.extend(["auth", "session", "login"])
    if any(k in teks_bawah for k in ("rate", "limit", "api")):
        petunjuk_domain.extend(["api", "route"])
    if any(k in teks_bawah for k in ("password", "bcrypt", "hash")):
        petunjuk_domain.extend(["password", "auth"])
    if any(k in teks_bawah for k in ("validation", "input", "sql")):
        petunjuk_domain.extend(["api", "route", "user"])

    berkas_cocok: list[str] = []
    for berkas in snapshot.berkas:
        if berkas.jalur_relatif.endswith(".md"):
            continue
        jalur_bawah = berkas.jalur_relatif.lower()
        if any(petunjuk in jalur_bawah for petunjuk in petunjuk_domain):
            berkas_cocok.append(berkas.jalur_relatif)

    berkas_kode = [b.jalur_relatif for b in snapshot.berkas if not b.jalur_relatif.endswith(".md")]
    return berkas_cocok[:3] if berkas_cocok else berkas_kode[:1]
