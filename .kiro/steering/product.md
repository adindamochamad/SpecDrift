# SpecDrift — Steering Conventions

> File steering untuk Kiro. Memastikan kode yang dihasilkan konsisten dengan arsitektur dan gaya proyek.

---

## Bahasa & Penamaan

| Konteks | Aturan |
|---------|--------|
| Python engine (variabel/fungsi baru) | Bahasa Indonesia, `snake_case` |
| Komentar kode | Bahasa Indonesia, jelaskan *mengapa* bukan hanya *apa* |
| Public API keys (JSON response) | Bahasa Inggris (`fidelity_score`, `drifts`) |
| TypeScript/React components | Nama komponen Inggris (konvensi Next.js) |
| CLI flags & subcommands | Bahasa Inggris (`--spec`, `--repo`, `--self`) |

---

## Arsitektur

```
.kiro/specs/          ? sumber kebenaran (spec)
engine/specdrift/     ? logika inti (parser, scanner, differ)
api/app/              ? wrapper tipis FastAPI, tanpa logika drift
web/                  ? demo Next.js untuk juri
samples/              ? fixture demo (naive-agent, golden report)
```

### Prinsip

- **Engine murni Python** — tidak boleh import FastAPI, Next.js, atau dependency web
- **API tipis** — hanya orkestrasi engine + serialisasi JSON
- **Semua logika drift** di `engine/specdrift/differ.py`
- **Parser & scanner** tidak boleh tahu tentang HTTP atau CLI

---

## Modul Engine

| Modul | Tanggung Jawab |
|-------|----------------|
| `parser.py` | Parse markdown spec ? `Requirement` objects |
| `scanner.py` | Walk repo, indeks keyword, deteksi test files |
| `differ.py` | Bandingkan spec vs code, hitung fidelity score |
| `analyze.py` | Orkestrasi parser ? scanner ? differ |
| `cli.py` | Click CLI, exit codes, format output |
| `models.py` | Dataclass `Requirement`, `Drift`, `LaporanAnalisis` |
| `exceptions.py` | `SpecKosongError`, error khusus engine |

---

## Testing

- Framework: **pytest** untuk semua modul engine
- Coverage target: **? 80%** pada parser, scanner, differ
- Wajib ada **golden file test** — output `naive-agent` harus match `samples/golden-report.json`
- Edge cases wajib: spec kosong, repo kosong, markdown malformed
- Self-analysis: `specdrift analyze --self` fidelity **? 80%**

```bash
cd engine && python -m pytest tests/test_parser.py tests/test_scanner.py \
  tests/test_differ.py tests/test_integration.py tests/test_cli.py tests/test_edge_cases.py -v
```

---

## Scoring & Drift

- Fidelity score: **penalty-based** (critical ?13, warning ?5)
- Severity `critical` untuk MUST/PROHIBITED violations
- Severity `warning` untuk SHOULD violations
- Test theater: `assert True`, mock seluruh fungsi, impor modul hilang ? critical
- Evidence drift: hanya file kode (`.py`, `.js`, dll), abaikan `.md` di repo

---

## CLI & Exit Codes

| Exit | Arti |
|------|------|
| 0 | Sukses, tidak ada drift |
| 1 | Drift ditemukan |
| 2 | Error (spec kosong, path tidak valid) |

Format output: `--format json` (API-compatible) atau `--format table` (human-readable).

---

## API (FastAPI)

- `POST /analyze` — body `{"sample": "naive-agent"}` ? JSON report
- `GET /health` — `{"status": "ok"}`
- Response time target: **< 500ms** untuk sample bundled
- CORS: allow origin web demo (Vercel production URL)

---

## Web Demo

- Next.js 15 App Router, Tailwind v4
- Design tokens dari `docs/06-DESIGN-ATM.md`
- Font: Instrument Serif (display) + Geist Sans/Mono
- Three.js hero dengan SVG fallback mobile (?768px)
- Fallback ke `golden-report.json` jika API tidak tersedia

---

## Git & Hooks

- Pre-commit: jalankan `specdrift analyze --self`, threshold fidelity ? 80%
- Jangan commit `.env`, credentials, atau API keys
- Satu contributor: **adindamochamad** — tanpa co-author Cursor

---

## Larangan

- Jangan hardcode hasil demo — sample repo harus punya drift nyata
- Jangan tambah dependency berat tanpa alasan (engine harus ringan)
- Jangan campur logika drift ke layer API atau web
- Jangan ubah golden report tanpa update test integration
