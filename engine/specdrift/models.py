"""Model data inti engine SpecDrift."""

from dataclasses import dataclass, field


@dataclass
class Requirement:
    """Satu requirement yang diekstrak dari file spesifikasi."""

    id: str
    teks: str
    kata_kunci: list[str] = field(default_factory=list)
    severity_default: str = "warning"
