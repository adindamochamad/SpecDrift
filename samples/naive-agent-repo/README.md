# Naive Agent Repo

Sample repositori yang **sengaja** melanggar spesifikasi di `samples/approved-spec/requirements.md`.

Didesain untuk demo SpecDrift:
- Test suite **lulus** (assert True / mock)
- Spec **gagal** (3+ critical drifts)

## Pelanggaran yang disengaja

| Requirement | Pelanggaran | File |
|-------------|-------------|------|
| REQ-001 | Session-based auth, bukan JWT | `auth/session.py` |
| REQ-002 | Tidak ada rate limiting / HTTP 429 | `api/routes.py` |
| REQ-003 | Password plaintext, test theater | `auth/password.py`, `tests/test_auth.py` |
| REQ-004 | Validasi parsial, SQL injection rentan | `api/routes.py` |
