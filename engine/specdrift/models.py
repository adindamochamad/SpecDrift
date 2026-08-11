"""Model data inti engine SpecDrift."""

from dataclasses import dataclass, field


@dataclass
class Requirement:
    """Satu requirement yang diekstrak dari file spesifikasi."""

    id: str
    teks: str
    kata_kunci: list[str] = field(default_factory=list)
    severity_default: str = "warning"


@dataclass
class BerkasCode:
    """Satu berkas sumber yang discan dari repositori."""

    jalur_relatif: str
    isi: str
    apakah_test: bool = False


@dataclass
class CodebaseSnapshot:
    """Snapshot codebase hasil scan untuk pencocokan drift."""

    berkas: list[BerkasCode] = field(default_factory=list)
    indeks_kata: dict[str, list[str]] = field(default_factory=dict)
    berkas_test: list[str] = field(default_factory=list)
    teks_gabungan: str = ""


@dataclass
class Drift:
    """Satu temuan ketidaksesuaian antara spec dan kode."""

    requirement_id: str
    severity: str
    spec_mengatakan: str
    kode_menunjukkan: str
    confidence: float
    berkas_terkait: list[str] = field(default_factory=list)


@dataclass
class DriftReport:
    """Laporan lengkap hasil analisis fidelitas spesifikasi."""

    fidelity_score: int
    drifts: list[Drift]
    requirements_checked: int
    requirements_matched: int
    metode: str = "pattern_v1"
