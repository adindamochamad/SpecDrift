"""Entry point FastAPI SpecDrift."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.config import ASAL_CORS_DIIZINKAN, SAMPLE_TERDAFTAR
from app.layanan import jalankan_analisis
from app.schemas import HealthResponse, LaporanAnalisisResponse, PermintaanAnalisis
from specdrift import __version__

aplikasi = FastAPI(
    title="SpecDrift API",
    description="HTTP wrapper untuk analisis fidelitas spesifikasi",
    version=__version__,
)

aplikasi.add_middleware(
    CORSMiddleware,
    allow_origins=ASAL_CORS_DIIZINKAN,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@aplikasi.get("/health", response_model=HealthResponse)
def cek_kesehatan() -> HealthResponse:
    """Health check untuk load balancer dan monitoring."""
    return HealthResponse(status="ok", version=__version__)


@aplikasi.post("/analyze", response_model=LaporanAnalisisResponse)
def analisis_sample(permintaan: PermintaanAnalisis) -> LaporanAnalisisResponse:
    """Jalankan analisis pada sample bawaan (demo hackathon)."""
    konfigurasi = SAMPLE_TERDAFTAR.get(permintaan.sample)
    if konfigurasi is None:
        daftar_sample = ", ".join(sorted(SAMPLE_TERDAFTAR))
        raise HTTPException(
            status_code=400,
            detail=f"Sample tidak dikenal: '{permintaan.sample}'. Tersedia: {daftar_sample}",
        )

    jalur_spec = konfigurasi["spec"]
    jalur_repo = konfigurasi["repo"]

    if not jalur_spec.is_file():
        raise HTTPException(status_code=500, detail=f"File spec tidak ditemukan: {jalur_spec}")
    if not jalur_repo.is_dir():
        raise HTTPException(status_code=500, detail=f"Direktori repo tidak ditemukan: {jalur_repo}")

    return jalankan_analisis(jalur_spec, jalur_repo)


# Alias untuk uvicorn: uvicorn app.main:app
app = aplikasi
