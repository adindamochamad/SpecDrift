"""SpecDrift engine — analisis fidelitas spesifikasi."""

from specdrift.analyze import analisis_repo
from specdrift.models import CodebaseSnapshot, Drift, DriftReport, Requirement
from specdrift.parser import parse_spesifikasi
from specdrift.scanner import scan_codebase

__version__ = "0.1.0"
__all__ = [
    "Requirement",
    "CodebaseSnapshot",
    "Drift",
    "DriftReport",
    "parse_spesifikasi",
    "scan_codebase",
    "analisis_repo",
    "__version__",
]
