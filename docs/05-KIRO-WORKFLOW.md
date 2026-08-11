# Kiro Workflow � Dokumentasi Penggunaan

> **Wajib untuk 20 poin "Kiro Usage".** Isi screenshot saat build berlangsung.
> Template ini � replace `[SCREENSHOT]` dengan gambar aktual.

---

## Overview

SpecDrift dibangun end-to-end menggunakan **Kiro spec-driven development**:

```
Spec (.kiro/specs/) ? Kiro implement ? SpecDrift verify ? Ship
        ?                                        ?
        ??????????? feedback loop ????????????????
```

---

## Phase 1: Spec First (Ready)

### Apa yang Dilakukan

Sebelum menulis kode apapun, MVP didefinisikan di `.kiro/specs/specdrift-mvp.md`.

### Kiro Feature Used
- **Spec files** � structured requirements document
- **Multimodal chat** � diskusi architecture sebelum implement

### Conversation Pattern

```
Developer: "I need a spec fidelity analyzer. Parse markdown specs,
           scan codebases, detect drift. Python CLI first."

Kiro: [Generates structured spec with requirements REQ-ENG-001 through REQ-ENG-010]

Developer: "Add requirement: MUST detect test theater patterns.
           Add: fidelity score 0-100. Add: --self flag for dogfooding."

Kiro: [Updates spec with new requirements]
```

### Screenshot Placeholder

| # | Deskripsi | File |
|---|-----------|------|
| 1 | Kiro chat � initial architecture discussion | `docs/assets/kiro-01-architecture.png` |
| 2 | Generated spec file in `.kiro/specs/` | `docs/assets/kiro-02-spec-file.png` |
| 3 | Spec review � iterating requirements | `docs/assets/kiro-03-spec-iteration.png` |

---

## Phase 2: Spec-to-Code (Build)

### Apa yang Dilakukan

Kiro mengimplement engine Python dari spec yang disetujui.

### Kiro Feature Used
- **Spec-to-code** � generate implementation from spec
- **Inline AI coding** � refine individual functions
- **Context-aware suggestions** � follow steering conventions

### Workflow

```
1. Open specdrift-mvp.md in Kiro
2. Command: "Implement the parser module per REQ-ENG-001 to REQ-ENG-003"
3. Review generated parser.py
4. Command: "Implement differ.py with drift detection per REQ-ENG-004 to REQ-ENG-007"
5. Run tests ? feed failures back to Kiro
6. Iterate until spec requirements met
```

### Most Impressive Code Generation

> *[Isi setelah build � contoh:]*
> "Kiro generated the complete `differ.py` drift detection logic from spec
> requirements in one pass, including test theater heuristics I hadn't explicitly
> specified � it inferred them from the REQ-003 password hashing example."

### Screenshot Placeholder

| # | Deskripsi | File |
|---|-----------|------|
| 4 | Spec-to-code command | `docs/assets/kiro-04-spec-to-code.png` |
| 5 | Generated parser.py | `docs/assets/kiro-05-generated-code.png` |
| 6 | Test feedback loop | `docs/assets/kiro-06-test-iteration.png` |

---

## Phase 3: Agent Hooks (Test)

### Apa yang Dilakukan

Pre-commit hook menjalankan SpecDrift pada repo sendiri sebelum setiap commit.

### Kiro Feature Used
- **Agent hooks** � automated workflow triggers

### Hook Configuration

File: `.kiro/hooks/pre-commit.md`

```markdown
# Pre-commit Hook: SpecDrift Self-Check

Trigger: before git commit
Action: Run `specdrift analyze --self`
Threshold: fidelity_score >= 80
On failure: Block commit with drift report
```

### Workflow Impact

```
Before hooks: Manual review, drift discovered in PR review
After hooks:  Drift caught at commit time, developer fixes immediately
```

### Screenshot Placeholder

| # | Deskripsi | File |
|---|-----------|------|
| 7 | Hook configuration in Kiro | `docs/assets/kiro-07-hooks-config.png` |
| 8 | Hook blocking commit on drift | `docs/assets/kiro-08-hook-block.png` |

---

## Phase 4: Steering (Conventions)

### Apa yang Dilakukan

Steering files memastikan Kiro generate code sesuai konvensi proyek.

### Kiro Feature Used
- **Steering files** � project conventions

File: `.kiro/steering/product.md`

```markdown
# SpecDrift Steering

## Language
- Python 3.11+
- Variable names for NEW code: Indonesian (snake_case)
- Comments: Indonesian
- Public API response keys: English

## Architecture
- Engine is pure Python, no web dependencies
- API is thin FastAPI wrapper
- All drift logic in engine/differ.py

## Testing
- pytest for all engine modules
- Golden file test for naive-agent-repo sample
- Self-analysis fidelity must be >= 80%
```

### Screenshot Placeholder

| # | Deskripsi | File |
|---|-----------|------|
| 9 | Steering file content | `docs/assets/kiro-09-steering.png` |

---

## Phase 5: Ship

### Apa yang Dilakukan

Deploy demo website + API + submit ke hackathon.

### Kiro Feature Used
- **Spec-to-code** � Next.js components from UI spec
- **Inline coding** � polish animations and styling

### Dogfooding Story (Powerful for Judges)

```
1. SpecDrift built from .kiro/specs/specdrift-mvp.md using Kiro
2. SpecDrift then analyzed its own repo: fidelity 87%
3. Found 2 minor drifts ? fixed ? re-analyzed: fidelity 94%
4. This IS the spec-driven workflow the hackathon celebrates
```

### Screenshot Placeholder

| # | Deskripsi | File |
|---|-----------|------|
| 10 | Self-analysis output (--self) | `docs/assets/kiro-10-dogfooding.png` |
| 11 | Fidelity improvement after fix | `docs/assets/kiro-11-fidelity-fix.png` |

---

## Summary Table (For README)

| Phase | Kiro Feature | What We Did | Impact |
|-------|-------------|-------------|--------|
| Ready | Spec files | Wrote MVP spec before code | Zero wasted implementation |
| Build | Spec-to-code | Engine from spec | 70% of engine generated |
| Test | Agent hooks | Pre-commit self-check | Drift caught at commit time |
| Conventions | Steering | Indonesian vars, pytest rules | Consistent code quality |
| Ship | Inline coding | Demo website polish | Professional presentation |

---

## Checklist Kiro Usage (Submission)

- [ ] `.kiro/` directory committed to repo
- [ ] `.kiro/specs/specdrift-mvp.md` exists and is substantive
- [ ] `.kiro/steering/product.md` exists
- [ ] `.kiro/hooks/pre-commit.md` exists
- [ ] README section "How Kiro Was Used" complete
- [ ] Demo video shows Kiro workflow (min 30 sec)
- [ ] Min 5 screenshots in docs/assets/
- [ ] Dogfooding `--self` command works

---

## Template Paragraf untuk Submission Form

```
SpecDrift was built entirely using Kiro's spec-driven development workflow.

1. SPEC FIRST: I wrote the complete MVP specification in .kiro/specs/specdrift-mvp.md
   before writing any code, defining 10 engine requirements with acceptance criteria.

2. SPEC-TO-CODE: Kiro generated the Python engine (parser, scanner, differ modules)
   directly from the spec. The drift detection algorithm and test theater heuristics
   were generated in a single spec-to-code pass.

3. AGENT HOOKS: I configured a pre-commit hook that runs SpecDrift self-analysis
   before every commit, blocking commits when spec fidelity drops below 80%.

4. STEERING: Steering files enforced Python conventions and testing requirements,
   ensuring consistent code quality across all Kiro-generated modules.

5. DOGFOODING: SpecDrift analyzes its own repository against its own spec �
   we found and fixed 2 drifts during development, improving fidelity from 87% to 94%.

This project is a meta-demonstration of the hackathon theme: Ready (spec), Spec (Kiro),
Ship (SpecDrift guard).
```
