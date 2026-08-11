"""Entry point FastAPI SpecDrift."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.config import ASAL_CORS_DIIZINKAN, SAMPLE_TERDAFTAR
from app.layanan import jalankan_analisis
from app.schemas import HealthResponse, LaporanAnalisisResponse, PermintaanAnalisis
from specdrift import __version__

DESKRIPSI_API = """
HTTP wrapper untuk **SpecDrift** — alat deteksi drift antara spesifikasi yang disetujui
dan implementasi kode aktual.

## Endpoints

| Method | Path | Deskripsi |
|--------|------|-----------|
| GET | `/health` | Health check |
| POST | `/analyze` | Analisis sample bawaan (`naive-agent`) |

## Dokumentasi interaktif

- **Swagger UI:** `/docs`
- **ReDoc:** `/redoc`
- **OpenAPI JSON:** `/openapi.json`

## Contoh cepat

```bash
curl -X POST http://localhost:8000/analyze \\
  -H "Content-Type: application/json" \\
  -d '{"sample": "naive-agent"}'
```

Response yang diharapkan: `fidelity_score: 61`, 3 drifts CRITICAL.
"""

TAG_METADATA = [
    {
        "name": "health",
        "description": "Health check untuk load balancer dan monitoring.",
    },
    {
        "name": "analyze",
        "description": "Jalankan analisis fidelitas spesifikasi pada sample bawaan.",
    },
]

aplikasi = FastAPI(
    title="SpecDrift API",
    description=DESKRIPSI_API,
    version=__version__,
    openapi_tags=TAG_METADATA,
    contact={
        "name": "SpecDrift — Ready, Spec, Ship Hackathon 2026",
        "url": "https://github.com/adindamochamad/SpecDrift",
    },
    license_info={"name": "MIT", "url": "https://opensource.org/licenses/MIT"},
)

aplikasi.add_middleware(
    CORSMiddleware,
    allow_origins=ASAL_CORS_DIIZINKAN,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@aplikasi.get("/health", response_model=HealthResponse, tags=["health"])
def cek_kesehatan() -> HealthResponse:
    """Health check untuk load balancer dan monitoring."""
    return HealthResponse(status="ok", version=__version__)


@aplikasi.post(
    "/analyze",
    response_model=LaporanAnalisisResponse,
    tags=["analyze"],
    summary="Analisis sample bawaan",
    responses={
        200: {
            "description": "Laporan drift berhasil dibuat",
            "content": {
                "application/json": {
                    "example": {
                        "fidelity_score": 61,
                        "requirements_checked": 4,
                        "requirements_matched": 1,
                        "metode": "pattern_v1",
                        "duration_ms": 12,
                        "drifts": [
                            {
                                "requirement_id": "REQ-001",
                                "severity": "critical",
                                "spec_mengatakan": "Authentication MUST use JWT tokens",
                                "kode_menunjukkan": "Session-based auth detected",
                                "confidence": 0.92,
                                "berkas_terkait": ["auth/session.py"],
                            }
                        ],
                    }
                }
            },
        },
        400: {"description": "Sample tidak dikenal"},
        500: {"description": "File spec atau repo sample tidak ditemukan"},
    },
)
def analisis_sample(permintaan: PermintaanAnalisis) -> LaporanAnalisisResponse:
    """Jalankan analisis pada sample bawaan (demo hackathon).

    Sample tersedia:
    - `naive-agent` — repo dengan 3 drift CRITICAL disengaja (fidelity 61%)
    """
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
