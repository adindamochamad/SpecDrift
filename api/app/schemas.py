"""Skema request/response API."""

from __future__ import annotations

from pydantic import BaseModel, Field


class PermintaanAnalisis(BaseModel):
    """Body POST /analyze."""

    sample: str = Field(
        default="naive-agent",
        description="Identifier sample bawaan (saat ini: naive-agent)",
        json_schema_extra={"examples": ["naive-agent"]},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [{"sample": "naive-agent"}],
        }
    }


class DriftResponse(BaseModel):
    """Satu drift dalam response JSON."""

    requirement_id: str
    severity: str
    spec_mengatakan: str
    kode_menunjukkan: str
    confidence: float
    berkas_terkait: list[str]


class LaporanAnalisisResponse(BaseModel):
    """Response lengkap analisis — cocok dengan CLI --format json + duration_ms."""

    fidelity_score: int
    requirements_checked: int
    requirements_matched: int
    metode: str
    drifts: list[DriftResponse]
    duration_ms: int


class HealthResponse(BaseModel):
    """Response GET /health."""

    status: str
    version: str
