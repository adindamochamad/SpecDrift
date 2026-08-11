# Rubric Map � SpecDrift ? 100 Poin Juri

> Mapping eksplisit setiap elemen proyek ke rubrik resmi hackathon.
> Tie-break order: Application Quality ? Kiro Usage ? Documentation ? Innovation ? Presentation

---

## Rubrik Resmi

| Kategori | Sub-kriteria | Poin |
|----------|---------------|------|
| **Application Quality** | Functionality & Completeness | 15 |
| | Real-World Value | 15 |
| | Code Quality | 10 |
| | **Subtotal** | **40** |
| **Kiro Usage** | Effective Use of Features | 10 |
| | Workflows | 10 |
| | **Subtotal** | **20** |
| **Documentation** | Completeness | 10 |
| | Setup Instructions | 10 |
| | **Subtotal** | **20** |
| **Innovation & Potential** | � | 15 |
| **Presentation** | � | 5 |
| **TOTAL** | | **100** |

---

## Application Quality � Target 34/40

### Functionality & Completeness (15) ? Target 13

| Bukti yang Juri Harus Lihat | Implementasi |
|----------------------------|--------------|
| CLI jalan out-of-the-box | `specdrift analyze --spec ... --repo ...` |
| Web demo interaktif | Button "Run SpecDrift" ? report dalam 3 detik |
| Sample repos included | `samples/naive-agent-repo/` + `samples/approved-spec/` |
| Output JSON + human-readable | `--format json` dan `--format table` |
| Edge case handled | Empty spec, empty repo ? graceful error |

**Proof artifact:** `engine/tests/test_analyze.py` � min 8 test cases

### Real-World Value (15) ? Target 13

| Bukti | Implementasi |
|-------|--------------|
| Problem nyata | Every agentic dev team faces spec drift |
| Bukan toy project | Pre-commit hook, CI integration story |
| Solves insomnia problem | "Tests pass, spec wrong" scenario |
| Target user jelas | Teams using Kiro spec-driven development workflow |

**Proof artifact:** README "The Problem" section + demo video hook

### Code Quality (10) ? Target 8

| Bukti | Implementasi |
|-------|--------------|
| Type hints Python | All public functions typed |
| Tests | pytest coverage ? 80% engine core |
| Clean structure | parser / scanner / differ / cli separation |
| No hardcoded demo lies | Sample repo actually has real drift patterns |
| Linting | ruff configured |

**Proof artifact:** `engine/tests/` + clean module structure

---

## Kiro Usage � Target 18/20

### Effective Use of Features (10) ? Target 9

| Kiro Feature | Cara Dipakai | Bukti |
|-------------|-------------|-------|
| **Spec files** | `.kiro/specs/specdrift-mvp.md` | Directory committed |
| **Spec-to-code** | Engine diimplement dari spec | Before/after di KIRO-WORKFLOW.md |
| **Steering** | `.kiro/steering/product.md` | Conventions enforced |
| **Agent hooks** | Pre-commit SpecDrift | `.kiro/hooks/pre-commit.md` |
| **Multimodal chat** | Architecture discussion | Screenshot di docs |

### Workflows (10) ? Target 9

| Workflow | Dokumentasi |
|----------|-------------|
| Spec ? Implement ? Test ? Ship | Timeline di KIRO-WORKFLOW.md |
| Dogfooding loop | SpecDrift analyzes own repo |
| Iteration story | "Spec v1 ? drift found ? spec v2 ? fidelity 94%" |

**Proof artifact:** `docs/05-KIRO-WORKFLOW.md` dengan min 5 screenshot

---

## Documentation � Target 16/20

### Completeness (10) ? Target 8

| Dokumen | Status |
|---------|--------|
| README.md (juri-facing) | ? |
| Architecture diagram | Target: `docs/assets/architecture.png` |
| API documentation | OpenAPI auto dari FastAPI |
| Kiro workflow writeup | ? docs/05 |
| Testing instructions | ? README section |

### Setup Instructions (10) ? Target 8

| Requirement | Implementasi |
|-------------|--------------|
| Prerequisites listed | Python 3.11+, Node 20+ |
| Step-by-step install | README Quick Try |
| Zero-config demo path | `./scripts/demo.sh` |
| Expected output documented | JSON example in README |
| Troubleshooting section | Common errors + fixes |

**Anti-pattern:** "Clone repo and figure it out" ? instant -5 poin

---

## Innovation & Potential � Target 12/15

| Angle | Score Impact |
|-------|-------------|
| Novel concept (spec fidelity) | +4 |
| Agent ecosystem fit | +3 |
| CI/GitHub Action roadmap | +2 |
| Open source MIT | +1 |
| Scalable to AST/semantic analysis v2 | +2 |

**Pitch scalability (30 detik):**
> "Today: text-based requirement matching. Tomorrow: AST semantic analysis, GitHub Action, IDE plugin. Every spec-driven team needs a fidelity gate before ship."

---

## Presentation � Target 4/5

| Element | Requirement |
|---------|-------------|
| Video ? 3 menit | Wajib |
| Shows working demo | Live SpecDrift run |
| Explains Kiro usage | Min 30 detik dedicated |
| Wow moment | Detik 45�90: side-by-side reveal |
| Clear audio + pacing | Script di 10-VIDEO-SCRIPT.md |

---

## Scorecard Template (Isi Setelah Build)

| Kategori | Target | Actual | Notes |
|----------|--------|--------|-------|
| App Quality � Functionality | 13 | | |
| App Quality � Value | 13 | | |
| App Quality � Code | 8 | | |
| Kiro � Features | 9 | | |
| Kiro � Workflows | 9 | | |
| Docs � Completeness | 8 | | |
| Docs � Setup | 8 | | |
| Innovation | 12 | | |
| Presentation | 4 | | |
| **TOTAL** | **84** | | |

---

## Tie-Break Advantage

Jika skor dekat dengan proyek lain, kita menang tie-break karena:

1. **Application Quality** � demo side-by-side lebih convincing dari slide
2. **Kiro Usage** � literal embodiment of "Spec to Ship" theme

---

## Red Flags yang Harus Dihindari (?poin)

| Red Flag | Penalty Est. |
|----------|-------------|
| Demo tidak jalan di mesin juri | ?20 to ?40 (fail screening) |
| `.kiro/` directory missing | Disqualified |
| Hardcoded demo results | ?15 App Quality |
| Kiro mentioned but not demonstrated | ?10 Kiro Usage |
| No testing instructions | ?10 Documentation |
| Video > 3 menit (judges may skip) | ?3 Presentation |
