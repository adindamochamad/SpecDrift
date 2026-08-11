# SpecDrift — Master Context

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
| **Peserta** | Solo — backend developer (PHP, Python, R, C++, MySQL) |
| **Verdict Stage 1** | **GO** (Win Index ~18–28%) |
| **Status** | Stage 2 — Build & Deploy (belum mulai coding) |

---

## One-Line Problem Statement

> **"What happens when your agent ships code that passes every test — but doesn't match the spec you approved?"**

Versi Indonesia:

> *"Apa yang terjadi kalau agent implement spec dengan percaya diri — semua test hijau — tapi kode tidak match spec yang kamu approve?"*

---

## Mekanisme Inti

SpecDrift membandingkan **spesifikasi yang disetujui** (`.kiro/specs/`, requirements markdown, atau structured spec) dengan **implementasi aktual** di codebase, lalu melaporkan **divergence** yang tidak tertangkap oleh test suite.

```
Approved Spec  ??compare???  Actual Code  ???  Drift Report
                                    ?
                              Test Suite
                              (12/12 PASS ? misleading!)
```

**Killer feature:** Spec Fidelity Score — persentase kesesuaian spec vs code, independen dari test pass rate.

---

## Mengapa Ide Ini Menang

1. **Align literal tema hackathon:** Ready ? **Spec** ? Ship
2. **Rubrik Kiro Usage 20 poin:** proyek = meta-manifestasi spec-driven development
3. **DeadDrop/BACKSTOP pattern:** failure mode insomnia-grade (confident + wrong + green CI)
4. **Lulus ChatGPT Test:** butuh repo, spec files, static analysis — bukan prompt wrapper
5. **Feasible solo 12 hari:** MVP = text diff + requirement extraction, bukan full AST v1
6. **Side-by-side demo natural:** spec | code | drift report dalam satu layar

---

## Peta Dokumen

| File | Isi |
|------|-----|
| [README.md](./README.md) | README untuk juri — setup, run, test |
| [docs/01-STRATEGI-HACKATHON.md](./docs/01-STRATEGI-HACKATHON.md) | Strategi menang lengkap |
| [docs/02-RUBRIC-MAP.md](./docs/02-RUBRIC-MAP.md) | Mapping ke rubrik 100 poin |
| [docs/03-DEMO-CONCEPT.md](./docs/03-DEMO-CONCEPT.md) | Side-by-side demo + wow moment |
| [docs/04-ARCHITECTURE.md](./docs/04-ARCHITECTURE.md) | Stack, API, engine design |
| [docs/05-KIRO-WORKFLOW.md](./docs/05-KIRO-WORKFLOW.md) | Dokumentasi penggunaan Kiro (wajib 20 poin) |
| [docs/06-DESIGN-ATM.md](./docs/06-DESIGN-ATM.md) | Riset visual + synthesis Stage 2 |
| [docs/07-TIMELINE-12-HARI.md](./docs/07-TIMELINE-12-HARI.md) | Rencana harian Aug 11–23 |
| [docs/08-METRIK-KEMENANGAN.md](./docs/08-METRIK-KEMENANGAN.md) | Win index & perbandingan ide |
| [docs/09-SUBMISSION-CHECKLIST.md](./docs/09-SUBMISSION-CHECKLIST.md) | Checklist submit ke Google Form |
| [docs/10-VIDEO-SCRIPT.md](./docs/10-VIDEO-SCRIPT.md) | Script demo video ?3 menit |
| [.kiro/specs/specdrift-mvp.md](./.kiro/specs/specdrift-mvp.md) | Spec MVP — dogfooding |
| [samples/](./samples/) | Sample repos untuk demo side-by-side |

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
??? engine/                    # Python spec diff engine
?   ??? specdrift/
?   ?   ??? parser.py          # Parse spec requirements
?   ?   ??? scanner.py         # Scan codebase
?   ?   ??? differ.py          # Compare & score
?   ?   ??? cli.py             # CLI entry
?   ??? pyproject.toml
?   ??? tests/
??? api/                       # FastAPI wrapper
?   ??? app/
??? web/                       # Next.js demo site
?   ??? app/
??? samples/                   # Demo fixtures
?   ??? naive-agent-repo/
?   ??? approved-spec/
??? scripts/
    ??? demo.sh
```

---

## Aturan Emas Build

1. **Satu fitur killer** — Spec Fidelity Score + drift report. Sisanya optional.
2. **Demo harus jalan tanpa API key** — juri tidak boleh stuck di setup.
3. **Dogfooding** — SpecDrift menganalisis repo SpecDrift sendiri.
4. **`.kiro/` directory wajib ada** — rules hackathon.
5. **Jangan loncat Stage 2 ATM** — riset visual dulu sebelum generate UI.
6. **Anti AI-generated look** — lihat checklist di `docs/06-DESIGN-ATM.md`.

---

## Quick Commands (Target — setelah build)

```bash
# CLI lokal
cd engine && pip install -e ".[dev]"
specdrift analyze --spec ../samples/approved-spec/requirements.md --repo ../samples/naive-agent-repo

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
| Live Demo | `[LIVE_URL]` |
| GitHub | https://github.com/adindamochamad/SpecDrift |
| Demo Video | `[VIDEO_URL]` |
| API | `[API_URL]` |

---

## Relasi dengan Proyek Lain

| Proyek | Relasi |
|--------|--------|
| **DriftLock** (`../driftlock/`) | Konsep "drift" serupa tapi domain berbeda (campaign/image brief). **Jangan reuse code** — hackathon butuh original work Aug 8–23. |
| **HeatRecall** (`../heatrecall/`) | Referensi struktur docs hackathon & submission workflow. |

---

## Sinyal Lanjut

| Perintah | Aksi |
|----------|------|
| `Stage 2 ATM` | Mulai riset visual 5–8 referensi |
| `Build engine` | Implement Python spec diff MVP |
| `Build web` | Next.js demo site setelah ATM selesai |
| `Status` | Update HACKATHON-STATUS.md |

---

*Terakhir diupdate: 11 Agustus 2026*
