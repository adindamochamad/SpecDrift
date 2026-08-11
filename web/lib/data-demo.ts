import type { LaporanAnalisis } from "./types";

/** Konten statis panel demo — cocok dengan samples/naive-agent-repo */

export const KONTEN_SPEC = `# Auth Module Requirements

## REQ-001: Authentication Mechanism
The system MUST implement JWT-based authentication
with access tokens and refresh tokens.
Session-based authentication is NOT acceptable.

## REQ-002: Rate Limiting
All API endpoints MUST enforce rate limiting of
100 requests per minute per IP address.
Exceeded limits MUST return HTTP status 429.

## REQ-003: Password Hashing
Passwords MUST be hashed using bcrypt with a
minimum cost factor of 12.
Plaintext password storage is prohibited.

## REQ-004: Input Validation
All user inputs MUST be validated and sanitized
before processing.`;

export const KONTEN_KODE = `# auth/session.py — session auth (bukan JWT)
def login(username, password, session):
    session["user"] = username
    session["authenticated"] = True
    return True

# api/routes.py — tanpa rate limiting
def get_user(user_id):
    return {"id": user_id}

# tests/test_auth.py — test theater
def test_login_berhasil():
    assert True  # tidak cek bcrypt

def test_login_dengan_mock():
    @patch("auth.session.login")
    def inner(mock_login):
        mock_login.return_value = True
        assert mock_login("u", "p", {}) is True`;

export const ESTIMASI_TES = "12/12 PASS";

/** Fallback production — cocok dengan samples/golden-report.json */
export const LAPORAN_DEMO_STATIS: LaporanAnalisis = {
  fidelity_score: 61,
  requirements_checked: 4,
  requirements_matched: 1,
  metode: "pattern_v1",
  duration_ms: 12,
  drifts: [
    {
      requirement_id: "REQ-001",
      severity: "critical",
      spec_mengatakan:
        "JWT with refresh tokens — session-based auth NOT acceptable",
      kode_menunjukkan:
        "Session-based auth in auth/session.py (forbidden pattern)",
      confidence: 0.92,
      berkas_terkait: ["auth/session.py", "api/routes.py"],
    },
    {
      requirement_id: "REQ-002",
      severity: "critical",
      spec_mengatakan: "Rate limit 100/min, return HTTP 429",
      kode_menunjukkan: "No rate limiting implementation found",
      confidence: 0.85,
      berkas_terkait: ["api/routes.py"],
    },
    {
      requirement_id: "REQ-003",
      severity: "critical",
      spec_mengatakan: "bcrypt cost ≥ 12 — plaintext prohibited",
      kode_menunjukkan:
        "Test theater: assert True without bcrypt verification",
      confidence: 0.92,
      berkas_terkait: ["tests/test_auth.py", "auth/password.py"],
    },
  ],
};
