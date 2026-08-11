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

1. **Engine is pure Python** ï¿½ no web framework dependencies in engine/
2. **API is thin wrapper** ï¿½ all logic in engine, API only routes
3. **Web calls API** ï¿½ no direct engine import in frontend
4. **Samples are fixtures** ï¿½ never modify during analysis, read-only
5. **Drift logic lives in differ.py** ï¿½ single source of truth

---

## File Structure

```
engine/specdrift/     ï¿½ core logic
api/app/              ï¿½ FastAPI routes
web/app/              ï¿½ Next.js pages
web/components/       ï¿½ React components
samples/              ï¿½ demo fixtures (read-only)
.kiro/                ï¿½ Kiro specs & config
docs/                 ï¿½ strategy & documentation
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
- **Hackathon Kiro:** hanya author **adindamochamad** — **JANGAN** `Co-authored-by: Cursor` atau trailer attribution Cursor
- Setup hooks: `./scripts/setup-git-hooks.sh` (wajib sekali per clone)

---

## Design Rules (Web)

- Custom hex colors only ï¿½ see design tokens in docs/06-DESIGN-ATM.md
- Font pairing: Instrument Serif + Geist Sans + Geist Mono
- No shadcn/ui default styling
- No Lucide icons as primary icons
- Demo panel is the visual centerpiece

---

## What NOT to Do

- Do NOT use Tailwind default colors (blue-500, etc.)
- Do NOT hardcode demo results ï¿½ analysis must be real
- Do NOT add features beyond MVP scope without updating spec
- Do NOT import web dependencies into engine
- Do NOT use English variable names for new Python code
