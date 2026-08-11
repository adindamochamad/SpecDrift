# SpecDrift � Master Context

> **Entry point tunggal.** Baca file ini dulu, lalu drill-down ke folder `docs/` sesuai kebutuhan.
> Paste file ini di awal sesi kerja Kiro sebagai konteks penuh.

---

## Identitas Proyek

| Field | Value |
|-------|-------|
| **Nama** | SpecDrift |
| **Tagline** | The spec fidelity guard for agentic development |
| **Hackathon** | [Ready, Spec, Ship Hackathon](https://codingagents.fyi/hackathon/kiro/) |
| **Sponsor** | Kiro |
| **Host** | John Crickett (Trivial Business Limited) |
| **Deadline** | 23 Agustus 2026, 23:59 UTC |
| **Peserta** | Solo � backend developer (PHP, Python, R, C++, MySQL) |
| **Verdict Stage 1** | **GO** (Win Index ~18�28%) |
| **Status** | Stage 2 — Build & Deploy (Day 10: docs + architecture) |

---

## One-Line Problem Statement

> **"What happens when your agent ships code that passes every test � but doesn't match the spec you approved?"**

Versi Indonesia:

> *"Apa yang terjadi kalau agent implement spec dengan percaya diri � semua test hijau � tapi kode tidak match spec yang kamu approve?"*

---

## Mekanisme Inti

SpecDrift membandingkan **spesifikasi yang disetujui** (`.kiro/specs/`, requirements markdown, atau structured spec) dengan **implementasi aktual** di codebase, lalu melaporkan **divergence** yang tidak tertangkap oleh test suite.

```
Approved Spec  ??compare???  Actual Code  ???  Drift Report
                                    ?
                              Test Suite
                              (12/12 PASS ? misleading!)
```

**Killer feature:** Spec Fidelity Score � persentase kesesuaian spec vs code, independen dari test pass rate.

---

## Mengapa Ide Ini Menang

1. **Align literal tema hackathon:** Ready ? **Spec** ? Ship
2. **Rubrik Kiro Usage 20 poin:** proyek = meta-manifestasi spec-driven development
3. **DeadDrop/BACKSTOP pattern:** failure mode insomnia-grade (confident + wrong + green CI)
4. **Lulus ChatGPT Test:** butuh repo, spec files, static analysis � bukan prompt wrapper
5. **Feasible solo 12 hari:** MVP = text diff + requirement extraction, bukan full AST v1
6. **Side-by-side demo natural:** spec | code | drift report dalam satu layar

---

## Peta Dokumen

| File | Isi |
|------|-----|
| [README.md](./README.md) | README untuk juri � setup, run, test |
| [docs/01-STRATEGI-HACKATHON.md](./docs/01-STRATEGI-HACKATHON.md) | Strategi menang lengkap |
| [docs/02-RUBRIC-MAP.md](./docs/02-RUBRIC-MAP.md) | Mapping ke rubrik 100 poin |
| [docs/03-DEMO-CONCEPT.md](./docs/03-DEMO-CONCEPT.md) | Side-by-side demo + wow moment |
| [docs/04-ARCHITECTURE.md](./docs/04-ARCHITECTURE.md) | Stack, API, engine design |
| [docs/05-KIRO-WORKFLOW.md](./docs/05-KIRO-WORKFLOW.md) | Dokumentasi penggunaan Kiro (wajib 20 poin) |
| [docs/06-DESIGN-ATM.md](./docs/06-DESIGN-ATM.md) | Riset visual + synthesis Stage 2 |
| [docs/07-TIMELINE-12-HARI.md](./docs/07-TIMELINE-12-HARI.md) | Rencana harian Aug 11�23 |
| [docs/08-METRIK-KEMENANGAN.md](./docs/08-METRIK-KEMENANGAN.md) | Win index & perbandingan ide |
| [docs/09-SUBMISSION-CHECKLIST.md](./docs/09-SUBMISSION-CHECKLIST.md) | Checklist submit ke Google Form |
| [docs/10-VIDEO-SCRIPT.md](./docs/10-VIDEO-SCRIPT.md) | Script demo video ?3 menit |
| [.kiro/specs/specdrift-mvp.md](./.kiro/specs/specdrift-mvp.md) | Spec MVP � dogfooding |
| [samples/](./samples/) | Sample repos untuk demo side-by-side |

---

## Build Progress (Log Memory)

| Hari | Tanggal | Selesai | EOD Check |
|------|---------|---------|-----------|
| Day 1 | 11 Agu | `engine/` init, `parser.py`, 10 unit tests | `pytest test_parser` ✅ |
| Day 2 | 12 Agu | `scanner.py`, `differ.py`, `analyze.py`, `cli.py` (minimal), `naive-agent-repo`, `golden-report.json`, 22 tests | `specdrift analyze` → 61% fidelity ✅ |
| Day 3 | 13 Agu | CLI polish, `--self`, coverage ≥80% | CLI end-to-end ✅ |
| Day 4 | 14 Agu | FastAPI `/analyze`, `/health`, deploy config | curl POST <500ms ✅ |
| Day 5 | 15 Agu | Next.js demo panel, wire API, fidelity animation | Run SpecDrift live ✅ |
| Day 6 | 16 Agu | Hero mesh, bento, Kiro timeline, impact, footer, responsive | Full page scroll ✅ |
| Day 7 | 17 Agu | Three.js hero, Lenis scroll, crosshair, scan loader polish, API fallback | `npm run build` ✅ |
| Day 8 | 18 Agu | E2E demo script, production check, 3 demo modes verified | `./scripts/demo.sh` ✅ |
| Day 9 | 19 Agu | `.kiro/` complete, 14 Kiro screenshots, README workflow, dogfooding 100% | `analyze --self` ✅ |
| Day 10 | 20 Agu | Architecture diagram, README polish, OpenAPI /docs, submission checklist | `./scripts/demo.sh` ✅ |

### Modul Engine (aktual)

| Modul | File | Status |
|-------|------|--------|
| Parser | `engine/specdrift/parser.py` | ✅ Day 1 |
| Scanner | `engine/specdrift/scanner.py` | ✅ Day 2 |
| Differ | `engine/specdrift/differ.py` | ✅ Day 2 |
| Analyze | `engine/specdrift/analyze.py` | ✅ Day 2 |
| CLI | `engine/specdrift/cli.py` | ✅ Day 3 |
| API | `api/` | ✅ Day 4 |
| Web | `web/` | ✅ Day 7 (Three.js + polish, deploy config) |

### Sample Demo (aktual)

| Fixture | Status | Catatan |
|---------|--------|---------|
| `samples/approved-spec/requirements.md` | ✅ | 4 requirements (REQ-001–004) |
| `samples/naive-agent-repo/` | ✅ | 3 critical drifts disengaja |
| `samples/golden-report.json` | ✅ | fidelity_score: 61, 3 drifts |

### Keputusan Teknis Day 2

- Fidelity score: penalty-based (critical −13, warning −5) → 3 critical = **61%**
- Drift evidence: hanya berkas kode (`.md` di repo diabaikan untuk matching)
- Test theater digabung ke drift REQ-003 (password/bcrypt)
- CLI butuh venv lokal: `python3 -m venv .venv && source .venv/bin/activate`

---

## Stack Teknis (Target)

| Layer | Tech | Alasan |
|-------|------|--------|
| Engine | Python 3.11+ | Backend strength, text parsing, CLI |
| API | FastAPI | Cepat, OpenAPI auto, async |
| Frontend | Next.js 15 + R3F | Demo site premium, Three.js hero |
| Motion | GSAP + Lenis | Awwwards-grade scroll |
| Deploy API | Railway / Fly.io | Gratis tier, cepat setup |
| Deploy Web | Vercel | Next.js native |
| Spec format | `.kiro/specs/*.md` | Align hackathon requirement |

---

## Struktur Repo (Target)

```
SpecDrift/
??? CONTEXT.md                 ? kamu di sini
??? README.md
??? docs/
??? .kiro/
?   ??? specs/
?   ??? steering/
??? engine/                    # Python spec diff engine ✅ Day 1–2
?   ??? specdrift/
?   ?   ??? parser.py          # ✅ Parse spec requirements
?   ?   ??? scanner.py         # ✅ Scan codebase + keyword index
?   ?   ??? differ.py          # ✅ Compare & score drift
?   ?   ??? analyze.py         # ✅ Orchestration
?   ?   ??? cli.py             # ⚠️ Minimal CLI (polish Day 3)
?   ??? pyproject.toml
?   ??? tests/                 # ✅ 22 tests PASS
??? api/                       # FastAPI wrapper ☐ Day 4
?   ??? app/
??? web/                       # Next.js demo site ☐ Day 5–7
?   ??? app/
??? samples/                   # Demo fixtures ✅ Day 2
?   ??? naive-agent-repo/      # ✅ 3 deliberate drifts
?   ??? approved-spec/         # ✅
?   ??? golden-report.json     # ✅
??? scripts/
    ??? demo.sh
```

---

## Aturan Emas Build

1. **Satu fitur killer** � Spec Fidelity Score + drift report. Sisanya optional.
2. **Demo harus jalan tanpa API key** � juri tidak boleh stuck di setup.
3. **Dogfooding** � SpecDrift menganalisis repo SpecDrift sendiri.
4. **`.kiro/` directory wajib ada** � rules hackathon.
5. **Jangan loncat Stage 2 ATM** � riset visual dulu sebelum generate UI.
6. **Anti AI-generated look** � lihat checklist di `docs/06-DESIGN-ATM.md`.

---

## Quick Commands (Target � setelah build)

```bash
# CLI lokal (butuh venv)
cd engine
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
specdrift analyze --spec ../samples/approved-spec/requirements.md --repo ../samples/naive-agent-repo
# Expected: Fidelity 61%, 3 CRITICAL drifts

# API lokal
cd api && uvicorn app.main:app --reload

# Web lokal
cd web && npm run dev

# Demo end-to-end
./scripts/demo.sh
```

---

## Placeholder URL (isi setelah deploy)

| Resource | URL |
|----------|-----|
| Live Demo | https://web-flax-xi-10.vercel.app |
| GitHub | https://github.com/adindamochamad/SpecDrift |
| Demo Video | `[VIDEO_URL]` |
| API | `[API_URL]` |

---

## Relasi dengan Proyek Lain

| Proyek | Relasi |
|--------|--------|
| **DriftLock** (`../driftlock/`) | Konsep "drift" serupa tapi domain berbeda (campaign/image brief). **Jangan reuse code** � hackathon butuh original work Aug 8�23. |
| **HeatRecall** (`../heatrecall/`) | Referensi struktur docs hackathon & submission workflow. |

---

## Sinyal Lanjut

| Perintah | Aksi |
|----------|------|
| `Stage 2 ATM` | Mulai riset visual 5�8 referensi |
| `Build engine` | Implement Python spec diff MVP |
| `Build web` | Next.js demo site setelah ATM selesai |
| `Status` | Update HACKATHON-STATUS.md |

---

*Terakhir diupdate: 20 Agustus 2026 (Day 10 EOD)*
