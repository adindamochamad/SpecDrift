# SpecDrift Product Steering

> Conventions for Kiro when generating code in this project.

---

## Project Identity

- **Name:** SpecDrift
- **Purpose:** Spec fidelity analyzer for agentic development
- **Hackathon:** Ready, Spec, Ship 2026 (Kiro sponsored)

---

## Language & Style

### Python (Engine + API)
- Python 3.11+
- **Variabel dan fungsi BARU:** nama Indonesia, snake_case
  - Contoh: `laporan_drift`, `skor_fidelitas`, `parse_spesifikasi()`
- **Comments:** bahasa Indonesia
- Type hints wajib untuk semua public functions
- Docstrings: English (OSS convention)
- Formatter: ruff
- Test framework: pytest

### TypeScript (Web)
- Next.js 15 App Router
- Components: PascalCase English (React convention)
- CSS variables for design tokens (see docs/06-DESIGN-ATM.md)
- Comments: Indonesian for non-obvious logic

---

## Architecture Rules

1. **Engine is pure Python** — no web framework dependencies in engine/
2. **API is thin wrapper** — all logic in engine, API only routes
3. **Web calls API** — no direct engine import in frontend
4. **Samples are fixtures** — never modify during analysis, read-only
5. **Drift logic lives in differ.py** — single source of truth

---

## File Structure

```
engine/specdrift/     — core logic
api/app/              — FastAPI routes
web/app/              — Next.js pages
web/components/       — React components
samples/              — demo fixtures (read-only)
.kiro/                — Kiro specs & config
docs/                 — strategy & documentation
```

---

## Testing Requirements

- Every engine module MUST have corresponding test file
- Golden file test MUST pass before any commit
- Self-analysis fidelity MUST be >= 80% before submission
- Run `pytest engine/tests/ -v` before committing

---

## Git Conventions

- Commit messages: English, conventional commits (feat:, fix:, docs:)
- No secrets in commits (.env always gitignored)
- `.kiro/` directory MUST be committed

---

## Design Rules (Web)

- Custom hex colors only — see design tokens in docs/06-DESIGN-ATM.md
- Font pairing: Instrument Serif + Geist Sans + Geist Mono
- No shadcn/ui default styling
- No Lucide icons as primary icons
- Demo panel is the visual centerpiece

---

## What NOT to Do

- Do NOT use Tailwind default colors (blue-500, etc.)
- Do NOT hardcode demo results — analysis must be real
- Do NOT add features beyond MVP scope without updating spec
- Do NOT import web dependencies into engine
- Do NOT use English variable names for new Python code
