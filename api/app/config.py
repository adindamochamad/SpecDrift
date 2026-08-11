"""Konfigurasi API SpecDrift."""

from __future__ import annotations

import os
from pathlib import Path

# Root monorepo (SpecDrift/)
AKAR_PROYEK = Path(__file__).resolve().parents[2]

# Path sample bawaan untuk demo
SAMPLE_SPEC = AKAR_PROYEK / "samples" / "approved-spec" / "requirements.md"
SAMPLE_REPO = AKAR_PROYEK / "samples" / "naive-agent-repo"

# Pemetaan identifier sample → path spec + repo
SAMPLE_TERDAFTAR: dict[str, dict[str, Path]] = {
    "naive-agent": {
        "spec": SAMPLE_SPEC,
        "repo": SAMPLE_REPO,
    },
}

# CORS: localhost untuk dev, override via env di production
_asal_cors_default = "http://localhost:3000,http://127.0.0.1:3000"
ASAL_CORS_DIIZINKAN = [
    asal.strip()
    for asal in os.getenv("CORS_ORIGINS", _asal_cors_default).split(",")
    if asal.strip()
]
