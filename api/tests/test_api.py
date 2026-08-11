"""Test endpoint API SpecDrift."""

from __future__ import annotations


def test_health_endpoint(klien_api) -> None:
    """GET /health mengembalikan status ok."""
    respons = klien_api.get("/health")
    assert respons.status_code == 200
    data = respons.json()
    assert data["status"] == "ok"
    assert "version" in data


def test_analyze_returns_expected_shape(klien_api) -> None:
    """POST /analyze mengembalikan struktur JSON yang benar."""
    respons = klien_api.post("/analyze", json={"sample": "naive-agent"})
    assert respons.status_code == 200
    data = respons.json()

    assert "fidelity_score" in data
    assert "requirements_checked" in data
    assert "requirements_matched" in data
    assert "metode" in data
    assert "duration_ms" in data
    assert "drifts" in data
    assert isinstance(data["drifts"], list)

    if data["drifts"]:
        drift = data["drifts"][0]
        assert "requirement_id" in drift
        assert "severity" in drift
        assert "spec_mengatakan" in drift
        assert "kode_menunjukkan" in drift
        assert "confidence" in drift
        assert "berkas_terkait" in drift


def test_analyze_matches_golden(klien_api, data_golden: dict) -> None:
    """POST /analyze naive-agent cocok dengan golden report (tanpa duration_ms)."""
    respons = klien_api.post("/analyze", json={"sample": "naive-agent"})
    assert respons.status_code == 200
    data = respons.json()

    assert data["fidelity_score"] == data_golden["fidelity_score"]
    assert data["requirements_checked"] == data_golden["requirements_checked"]
    assert data["requirements_matched"] == data_golden["requirements_matched"]
    assert data["metode"] == data_golden["metode"]
    assert len(data["drifts"]) == len(data_golden["drifts"])

    for drift_api, drift_golden in zip(
        sorted(data["drifts"], key=lambda d: d["requirement_id"]),
        sorted(data_golden["drifts"], key=lambda d: d["requirement_id"]),
    ):
        assert drift_api["requirement_id"] == drift_golden["requirement_id"]
        assert drift_api["severity"] == drift_golden["severity"]
        assert drift_api["berkas_terkait"] == drift_golden["berkas_terkait"]


def test_analyze_performance_under_500ms(klien_api) -> None:
    """Analisis sample bawaan harus selesai dalam < 500ms."""
    respons = klien_api.post("/analyze", json={"sample": "naive-agent"})
    assert respons.status_code == 200
    data = respons.json()
    assert data["duration_ms"] < 500


def test_analyze_unknown_sample_returns_400(klien_api) -> None:
    """Sample tidak dikenal mengembalikan 400."""
    respons = klien_api.post("/analyze", json={"sample": "tidak-ada"})
    assert respons.status_code == 400
    assert "tidak dikenal" in respons.json()["detail"].lower()


def test_analyze_default_sample(klien_api) -> None:
    """POST tanpa body eksplisit memakai default naive-agent."""
    respons = klien_api.post("/analyze", json={})
    assert respons.status_code == 200
    assert respons.json()["fidelity_score"] == 61


def test_cors_headers_present(klien_api) -> None:
    """Preflight OPTIONS mengembalikan header CORS."""
    respons = klien_api.options(
        "/analyze",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
        },
    )
    assert respons.status_code == 200
    assert "access-control-allow-origin" in respons.headers


def test_openapi_docs_available(klien_api) -> None:
    """Dokumentasi OpenAPI tersedia di /docs, /redoc, dan /openapi.json."""
    assert klien_api.get("/docs").status_code == 200
    assert klien_api.get("/redoc").status_code == 200

    respons = klien_api.get("/openapi.json")
    assert respons.status_code == 200
    schema = respons.json()
    assert schema["info"]["title"] == "SpecDrift API"
    assert "/analyze" in schema["paths"]
    assert "/health" in schema["paths"]
