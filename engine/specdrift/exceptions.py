"""Pengecualian khusus engine SpecDrift."""


class SpecDriftError(Exception):
    """Basis error untuk engine SpecDrift."""


class SpecKosongError(SpecDriftError):
    """Dilempar saat file spesifikasi kosong atau hanya whitespace."""
