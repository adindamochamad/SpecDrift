"""SpecDrift engine — analisis fidelitas spesifikasi."""

from specdrift.models import Requirement
from specdrift.parser import parse_spesifikasi

__version__ = "0.1.0"
__all__ = ["Requirement", "parse_spesifikasi", "__version__"]
