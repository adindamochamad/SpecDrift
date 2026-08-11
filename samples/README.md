# Sample Fixtures � SpecDrift Demo

> Repositori contoh untuk demo side-by-side hackathon.

---

## Struktur

```
samples/
??? approved-spec/
?   ??? requirements.md       # Spec yang disetujui (4 requirements)
??? naive-agent-repo/         # Implementasi agent yang salah (TODO: build)
?   ??? auth/session.py       # Violates REQ-001: session auth, not JWT
?   ??? api/routes.py         # Violates REQ-002: no rate limiting
?   ??? tests/test_auth.py    # Violates REQ-003: test theater
?   ??? README.md
??? golden-report.json        # Expected drift report output (TODO: generate)
```

---

## Expected Analysis Result

When running:

```bash
specdrift analyze \
  --spec samples/approved-spec/requirements.md \
  --repo samples/naive-agent-repo
```

Expected output:

| Metric | Value |
|--------|-------|
| Fidelity Score | ~61% |
| CRITICAL drifts | 3 |
| WARNING drifts | 0�1 |

### Drifts

| ID | Severity | Spec Says | Code Shows |
|----|----------|-----------|------------|
| REQ-001 | CRITICAL | JWT with refresh tokens | Session-based auth in `auth/session.py` |
| REQ-002 | CRITICAL | Rate limit 100/min, return 429 | No rate limiting in `api/routes.py` |
| REQ-003 | CRITICAL | bcrypt cost ? 12 | Test uses `assert True` without bcrypt check |

---

## Status

- [x] `approved-spec/requirements.md` � written
- [x] `naive-agent-repo/` — 3 critical drifts (session, no rate limit, plaintext + test theater)
- [x] `golden-report.json` — fidelity 61%, 3 drifts

---

## Catatan untuk Demo Video

Sample repo sengaja didesain agar:
1. Test suite **pass** (semua assert True / mock)
2. Spec **fail** (3 critical drifts jelas)
3. Kontras 180� untuk wow moment juri
