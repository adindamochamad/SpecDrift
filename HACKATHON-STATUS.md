# SpecDrift � Hackathon Status

> [Ready, Spec, Ship Hackathon 2026](https://codingagents.fyi/hackathon/kiro/) � Deadline **23 Agustus 2026, 23:59 UTC**

**Verdict Stage 1:** GO SpecDrift (Win Index ~18�28%)
**Stage saat ini:** 2 — Build & Deploy (Day 4 API layer selesai, deploy config ready)

---

## Placeholder URL (isi setelah deploy)

| Resource | URL |
|----------|-----|
| Live Demo | `[LIVE_URL]` |
| GitHub | https://github.com/adindamochamad/SpecDrift |
| Demo Video | `[VIDEO_URL]` |
| API | `[API_URL]` |

---

## Progress Checklist

### Selesai � Stage 1 (Ideation)

| # | Item | Bukti |
|---|------|-------|
| 1 | Evaluasi 3 ide (SpecDrift, TestTheater, MigrationTrap) | `docs/08-METRIK-KEMENANGAN.md` |
| 2 | 9 Lensa scoring | Avg 8.4/10 |
| 3 | DeadDrop checklist 6/6 | `docs/01-STRATEGI-HACKATHON.md` |
| 4 | ChatGPT Test LULUS | `docs/01-STRATEGI-HACKATHON.md` |
| 5 | Verdict GO | `CONTEXT.md` |
| 6 | Demo concept side-by-side | `docs/03-DEMO-CONCEPT.md` |
| 7 | Rubric mapping 100 poin | `docs/02-RUBRIC-MAP.md` |
| 8 | Design ATM research | `docs/06-DESIGN-ATM.md` |
| 9 | Timeline 12 hari | `docs/07-TIMELINE-12-HARI.md` |
| 10 | Video script | `docs/10-VIDEO-SCRIPT.md` |
| 11 | `.kiro/specs/specdrift-mvp.md` | 10 requirements |
| 12 | Google Form registrasi | User confirmed |

### Belum � Stage 2 (Build)

| # | Item | Target Hari | Status |
|---|------|-------------|--------|
| 13 | Python engine (parser, scanner, differ) | Day 1-3 | ✅ |
| 14 | CLI `specdrift analyze` | Day 3 | ✅ |
| 15 | Sample naive-agent-repo | Day 2 | ✅ |
| 16 | Golden report JSON | Day 2 | ✅ |
| 17 | FastAPI `/analyze` | Day 4 | ✅ |
| 18 | API deploy (Railway/Fly) | Day 4 | ⏳ config ready |
| 19 | Next.js demo website | Day 5�7 | ? |
| 20 | Web deploy (Vercel) | Day 7 | ? |
| 21 | Three.js hero | Day 7 | ? |
| 22 | Kiro workflow screenshots | Day 9 | ? |
| 23 | Architecture diagram | Day 10 | ? |
| 24 | Demo video ? 3 min | Day 11 | ? |
| 25 | Fresh clone test | Day 12 | ? |
| 26 | Google Form submit | Day 12�13 | ? |

---

## Rubric Self-Score (Update Setelah Build)

| Kategori | Target | Actual |
|----------|--------|--------|
| Application Quality | 34/40 | |
| Kiro Usage | 18/20 | |
| Documentation | 16/20 | |
| Innovation & Potential | 12/15 | |
| Presentation | 4/5 | |
| **TOTAL** | **84/100** | |

---

## Daily Log

### 14 Agustus 2026 — Day 4 ✅

**Focus:** API Layer

- `api/app/main.py` — FastAPI dengan GET `/health`, POST `/analyze`
- `api/app/layanan.py` — orkestrasi engine + serialisasi JSON (cocok CLI `--format json`)
- `api/app/config.py` — CORS via `CORS_ORIGINS`, sample `naive-agent` terdaftar
- `api/Dockerfile` + `railway.toml` — siap deploy monorepo
- Tests: `api/tests/test_api.py` — **7 pytest PASS** (golden match, <500ms, CORS)
- **EOD check:** `curl POST /analyze` → fidelity 61%, duration ~3ms ✅

**Next (Day 5):** Next.js demo panel, wire ke API

### 13 Agustus 2026 — Day 3 ✅

**Focus:** CLI + Engine Polish

- `cli.py` — `--format json|table`, `--self` dogfooding, exit codes 0/1/2, severity warna
- `differ.py` — test theater heuristics lengkap (assert True, mock/patch, impor modul hilang)
- `differ.py` — mode `self` skip REQ-ENG-006/007, petunjuk MVP untuk evaluasi engine
- `parser.py` — ekstraksi keyword lebih akurat (skip threshold 80%, cost factor bcrypt)
- Tests: `test_cli.py`, `test_edge_cases.py` — **37 pytest PASS**
- Coverage: parser 100%, scanner 91%, differ 87% (total 91%)
- **EOD check:** `specdrift analyze --self` → Fidelity 100%, `analyze` sample → 61% ✅

**Next (Day 4):** FastAPI `/analyze`, `/health`, deploy API

### 12 Agustus 2026 — Day 2 ✅

**Focus:** Scanner + Differ Core

- `engine/specdrift/scanner.py` — walk direktori, indeks kata kunci, deteksi test files
- `engine/specdrift/differ.py` — pattern-based drift (MUST/PROHIBITED/test theater), fidelity penalty
- `engine/specdrift/analyze.py` — orkestrasi parser → scanner → differ
- `engine/specdrift/cli.py` — minimal `specdrift analyze` (table + JSON)
- `samples/naive-agent-repo/` — session auth, no rate limit, plaintext + test theater
- `samples/golden-report.json` — expected output (61% fidelity, 3 critical)
- Tests: `test_scanner.py`, `test_differ.py`, `test_integration.py` — **22 pytest PASS**
- **EOD check:** `specdrift analyze --spec ... --repo ...` → Fidelity 61%, 3 CRITICAL ✅

**Next (Day 3):** CLI polish (`--self`, rich table), test theater heuristics lengkap, coverage ≥80%

### 11 Agustus 2026 — Day 1 ✅
- Stage 1 complete � GO SpecDrift
- Full context folder created at `/Users/mac/Development/SpecDrift/`
- Git repo live: https://github.com/adindamochamad/SpecDrift
- Git hooks + attribution rule installed
- **Day 1 EOD:** engine/ init, parser.py + 10 unit tests PASS

---

## Quick Commands (After Build)

```bash
# Full demo (butuh venv di engine/)
./scripts/demo.sh

# CLI only
cd engine && source .venv/bin/activate
specdrift analyze \
  --spec ../samples/approved-spec/requirements.md \
  --repo ../samples/naive-agent-repo
# Expected: exit 1, Fidelity 61%, 3 CRITICAL drifts

# Self-analysis (Day 3 polish)
specdrift analyze --self

# API (Day 4)
cd ../api
uvicorn app.main:app --reload --port 8000
# curl -X POST http://localhost:8000/analyze -H "Content-Type: application/json" -d '{"sample":"naive-agent"}'
```

---

## Blockers

| Blocker | Status | Action |
|---------|--------|--------|
| None currently | � | � |

---

*Update file ini setiap hari selama build.*
