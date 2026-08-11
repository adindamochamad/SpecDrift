# Timeline 12 Hari � SpecDrift

> **11 Agustus ? 23 Agustus 2026** (deadline 23:59 UTC ? 24 Agust 06:59 WIB)

---

## Overview

```
Week 1 (Aug 11-17): ENGINE + API + SAMPLES
Week 2 (Aug 18-23): WEB + DOCS + VIDEO + SUBMIT
```

---

## Hari 1 � Senin, 11 Agustus ?

**Focus:** Setup + Engine Foundation

| Task | Output | Status |
|------|--------|--------|
| Buat folder SpecDrift + docs strategi | `/SpecDrift/` complete context | ? |
| Init Python engine project | `engine/pyproject.toml` | ✅ |
| Implement `parser.py` | Parse markdown → requirements | ✅ |
| Sample spec file | `samples/approved-spec/requirements.md` | ✅ |
| Unit tests parser | `engine/tests/test_parser.py` | ✅ |

**End of day check:** `pytest tests/test_parser.py -v` passes

---

## Hari 2 — Selasa, 12 Agustus ✅

**Focus:** Scanner + Differ Core

| Task | Output | Status |
|------|--------|--------|
| Implement `scanner.py` | Codebase walk + keyword index | ✅ |
| Implement `differ.py` v1 | Pattern-based drift detection | ✅ |
| Create naive-agent-repo sample | 3+ deliberate drifts | ✅ |
| Golden report JSON | `samples/golden-report.json` | ✅ |
| Integration test | analyze naive-agent → matches golden | ✅ |
| Minimal CLI | `specdrift analyze` (bonus Day 2) | ✅ |

**End of day check:** `specdrift analyze --spec ... --repo ...` prints drift report ✅

---

## Hari 3 � Rabu, 13 Agustus

**Focus:** CLI + Engine Polish

| Task | Output |
|------|--------|
| Implement `cli.py` | click CLI with --format json/table | ✅ |
| `--self` command | Dogfooding analysis | ✅ |
| Test theater heuristics | Detect assert True, mock patterns | ✅ |
| Fidelity score algorithm | Weighted scoring 0-100 | ✅ |
| Engine test coverage ≥ 80% | pytest --cov report | ✅ |

**End of day check:** CLI works end-to-end, tests green ✅

---

## Hari 4 � Kamis, 14 Agustus ✅


**Focus:** API Layer

| Task | Output | Status |
|------|--------|--------|
| FastAPI project setup | `api/app/main.py` | ✅ |
| POST `/analyze` endpoint | Returns golden report for sample | ✅ |
| GET `/health` | Health check | ✅ |
| CORS config | Allow web origin | ✅ |
| API tests | pytest api tests (7 PASS) | ✅ |
| Deploy API to Railway/Fly.io | `api/Dockerfile` + `railway.toml` | ⏳ config ready |

**End of day check:** `curl POST /analyze` returns JSON in < 500ms ✅ (~3ms lokal)

---

## Hari 5 — Jumat, 15 Agustus ✅

**Focus:** Web — Foundation + Demo Panel

| Task | Output | Status |
|------|--------|--------|
| Next.js 15 project init | `web/` with App Router | ✅ |
| Design tokens in globals.css | Custom palette from ATM doc | ✅ |
| Font setup | Instrument Serif + Geist | ✅ |
| SideBySideDemo component | 3-panel layout (static data first) | ✅ |
| Wire to API | "Run SpecDrift" button fetches /analyze | ✅ |
| Fidelity counter animation | 0 → 61 animated | ✅ |

**End of day check:** Demo panel works locally with live API data ✅

## Hari 6 — Sabtu, 16 Agustus ✅

**Focus:** Web — Hero + Sections

| Task | Output | Status |
|------|--------|--------|
| Hero section | Headline + gradient mesh bg | ✅ |
| HowItWorks bento grid | 3-step visual | ✅ |
| Impact comparison section | Before/after | ✅ |
| KiroWorkflow section | Timeline + screenshot placeholders | ✅ |
| Footer | GitHub link, MIT, Kiro badge | ✅ |
| Responsive mobile pass | Vertical stack demo panels | ✅ |

**End of day check:** Full page scrollable, all sections present ✅

---

## Hari 7 � Minggu, 17 Agustus ✅

**Focus:** Web � Polish + Three.js

| Task | Output | Status |
|------|--------|--------|
| Three.js hero scene | SpecDriftScene (document drift visual) | ✅ |
| Drift highlight animations | Sequential pulse on CRITICAL items | ✅ |
| Scan line loading state | Custom loader | ✅ |
| Custom crosshair pointer in demo section | Crosshair | ✅ |
| Lenis smooth scroll | Premium scroll feel | ✅ |
| Deploy web to Vercel | Live demo URL | ✅ |

**End of day check:** https://web-flax-xi-10.vercel.app live ✅

---

## Hari 8 — Buffer Day — Senin, 18 Agustus ✅

**Focus:** Integration + Bug Fixes

| Task | Output | Status |
|------|--------|--------|
| End-to-end test on production | All 3 demo modes work | ✅ |
| `./scripts/demo.sh` | One-command demo for judges | ✅ |
| `./scripts/cek-produksi.sh` | Production smoke + PageSpeed | ✅ |
| Fix any production bugs | Stable demo | ✅ |
| Lighthouse audit | Performance ≥ 85 (mobile SVG fallback) | ✅ |
| Mobile testing | Vertical stack, SVG hero fallback | ✅ |

**End of day check:** `./scripts/demo.sh` exits 0 ✅

---

## Hari 9 — Selasa, 19 Agustus ✅

**Focus:** Kiro Documentation

| Task | Output | Status |
|------|--------|--------|
| `.kiro/specs/specdrift-mvp.md` | Final spec file + implementation status | ✅ |
| `.kiro/steering/product.md` | Steering conventions | ✅ |
| `.kiro/hooks/pre-commit.md` | Hook documentation | ✅ |
| Kiro workflow screenshots | 14 PNG in docs/assets/ | ✅ |
| Update README "How Kiro Was Used" | Complete section | ✅ |
| Dogfooding run + screenshot | --self → 100% fidelity | ✅ |

**End of day check:** `.kiro/` complete, min 5 screenshots, dogfooding works ✅

---

## Hari 10 � Rabu, 20 Agustus

**Focus:** Documentation + Architecture

| Task | Output | Status |
|------|--------|--------|
| Architecture diagram | docs/assets/architecture.png | ✅ |
| README polish (juri-facing) | Testing instructions verified | ✅ |
| API docs (OpenAPI) | /docs endpoint | ✅ |
| HACKATHON-STATUS.md update | All checkboxes | ✅ |
| GitHub repo public | Clean commit history | ✅ |

**End of day check:** `./scripts/demo.sh` exit 0 · `/docs` available · architecture.png in README ✅

---

## Hari 11 � Kamis, 21 Agustus

**Focus:** Demo Video

| Task | Output |
|------|--------|
| Record screen capture | Demo flow + CLI + dogfooding |
| Voiceover recording | Follow 10-VIDEO-SCRIPT.md |
| Edit to ? 3 minutes | YouTube upload (unlisted) |
| Thumbnail | Custom, not generic |

---

## Hari 12 � Jumat, 22 Agustus

**Focus:** Submit + Final QA

| Task | Output |
|------|--------|
| Fresh clone test | New machine simulation |
| Submission checklist | 09-SUBMISSION-CHECKLIST.md all ? |
| Google Form submit | Repo + video + details |
| Discord #hackathon announce | Optional |
| Buffer for fixes | Last-minute bugs |

---

## Hari 13 � BUFFER � Sabtu, 23 Agustus

**Deadline day.** Only emergency fixes. Submit before 23:59 UTC.

---

## Daily Standup Template

```markdown
## SpecDrift � [DATE]

### Yesterday
- 

### Today
- 

### Blockers
- 

### Rubric self-score update
- App Quality: /40
- Kiro Usage: /20
- Docs: /20
- Innovation: /15
- Presentation: /5
- TOTAL: /100
```

---

## Cut List (If Behind Schedule)

Priority order � cut from bottom:

1. ~~Three.js hero~~ ? static SVG
2. ~~Custom crosshair pointer~~ ? default
3. ~~Lenis smooth scroll~~ ? native scroll
4. ~~Upload via web~~ ? pre-loaded samples only
5. ~~GitHub Action story~~ ? README mention only
6. **NEVER CUT:** Engine, CLI, sample repo, demo panel, README, video, `.kiro/`
