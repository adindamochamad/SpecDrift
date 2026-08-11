# Strategi Hackathon � SpecDrift

> Dokumen strategis lengkap untuk memenangkan Ready, Spec, Ship Hackathon.

---

## 1. Konteks Kompetisi

| Item | Detail |
|------|--------|
| Hackathon | [Ready, Spec, Ship](https://codingagents.fyi/hackathon/kiro/) |
| Sponsor | Kiro |
| Host | John Crickett, Angie Jones, Gregor Ojstersek |
| Prize pool | $9,600 � **hanya top 3** |
| Deadline | 23 Agustus 2026, 23:59 UTC |
| Peserta | Solo, sudah submit Google Form |
| Edisi | Pertama � **belum ada pemenang sebelumnya** |
| Baseline | [Code with Kiro 2025](https://kiro.devpost.com/project-gallery) (~10K peserta, 552 submission) |

### Perbedaan vs Kiro 2025

| Aspek | Kiro 2025 (Devpost) | Ready Spec Ship 2026 |
|-------|---------------------|----------------------|
| Prize | $100K, 100 winners | $9.6K, **3 winners** |
| Fokus | Breadth (banyak kategori) | **Depth** � harus top 3 overall |
| Tema | Open | **Spec to Ship** eksplisit |
| Juri | AWS/Kiro panel | Coding agents thought leaders |
| Competition | Sangat crowded | Lebih kecil, tapi bar lebih tinggi |

**Implikasi:** Tidak cukup "bagus" � harus **memorable + on-theme + runnable**.

---

## 2. Positioning SpecDrift

### Elevator Pitch (15 detik)

> "SpecDrift catches when your AI agent ships code that passes all tests but doesn't match your approved spec. Tests ask 'does it break?' � we ask 'does it match what you agreed to build?'"

### Positioning Statement

```
For developers using Kiro spec-driven development
who approve specs before implementation,
SpecDrift is a spec fidelity analyzer
that detects divergence between approved requirements and actual code.
Unlike linters or test runners,
SpecDrift validates intent � not just syntax.
```

### Differentiation vs Kompetitor

| Proyek | Fokus | SpecDrift vs |
|--------|-------|--------------|
| KiroSpecGuard (Kiro 2025 winner) | Security bugs saat coding | Kita: **spec fidelity**, bukan security |
| ESLint / Ruff | Code style & lint rules | Kita: **business requirements** dari spec |
| Test suite | Runtime behavior | Kita: **intent match** � test bisa pass tapi salah spec |
| ChatGPT "review my code" | Generic feedback | Kita: **structured diff** spec vs implementation |

---

## 3. Meta-Reading Juri

### Siapa Juri & Apa yang Mereka Pedulikan

| Juri | Background | Hot Button |
|------|------------|------------|
| **John Crickett** | Coding agents thought leader, Coding Agents FYI | Spec-driven dev, agent workflows, shipping discipline |
| **Angie Jones** | Testing & quality engineering authority | Test quality, false confidence, guardrails |
| **Gregor Ojstersek** | Engineering leadership, developer experience | Practical tools, real-world value |

### Apa yang Akan Mereka Suka

1. Proyek **literal manifestasi** tema "Spec to Ship"
2. Demo **side-by-side** � spec vs code vs drift (BACKSTOP pattern)
3. **Dogfooding** � tool menganalisis repo sendiri
4. `.kiro/` directory dengan spec yang rapi
5. README yang bisa diikuti juri tanpa tanya author

### Apa yang Akan Mereka Benci

1. ChatGPT wrapper dengan UI cantik
2. Fitur di demo tapi hardcoded / simulated
3. README "coming soon" tanpa instruksi test
4. Kiro hanya disebut di README, tidak terlihat di workflow
5. Todo app / generic AI assistant

---

## 4. Strategi Rubrik 100 Poin

Target skor: **? 85/100**

| Kriteria | Bobot | Target | Strategi |
|----------|-------|--------|----------|
| Application Quality | 40 | 34+ | Demo jalan, sample repo included, fidelity score akurat |
| Kiro Usage | 20 | 18+ | Spec-first build, hooks, steering � dokumentasi dengan screenshot |
| Documentation | 20 | 16+ | README juri-friendly, testing instructions, architecture diagram |
| Innovation & Potential | 15 | 12+ | CI plugin story, open-source, agent ecosystem fit |
| Presentation | 5 | 4+ | Video 3 menit dengan wow moment di detik 45�90 |

Detail mapping: [02-RUBRIC-MAP.md](./02-RUBRIC-MAP.md)

---

## 5. DeadDrop Checklist � Score 6/6

| # | Pertanyaan | SpecDrift |
|---|------------|-----------|
| 1 | Failure mode insomnia-grade? | ? Agent confident, tests green, spec wrong |
| 2 | Stakes demo setinggi mungkin? | ? "Shipped wrong product to production" |
| 3 | Side-by-side comparison? | ? Spec panel vs Code panel vs Drift report |
| 4 | Problem = 1 kalimat tanya? | ? "What happens when agent ships code that passes tests but not spec?" |
| 5 | Sentuh criteria eksplisit? | ? "Spec" = bintang demo, bukan supporting role |
| 6 | Nama = mekanisme jelas? | ? "Drift" from spec � 7/10 engineer bisa tebak |

---

## 6. ChatGPT Test � LULUS

| Pertanyaan | Jawaban |
|------------|---------|
| Bisa di-prompt ChatGPT dengan hasil setara? | **Tidak** � butuh repo access, spec parsing, codebase scan, structured scoring |
| Ada data proprietary? | Spec files + codebase structure = context spesifik |
| Multi-step workflow? | Parse ? Extract requirements ? Scan code ? Match ? Score |
| Feedback loop? | Pre-commit hook, CI integration story |

---

## 7. Strategi Demo (5 Menit Juri)

### Urutan Presentasi

```
0:00  Hook � "12/12 tests pass. Spec fidelity: 61%. Would you ship?"
0:15  Problem � side-by-side spec vs code (visual)
0:45  Live demo � click "Run SpecDrift" ? instant report
1:30  How it works � 3 step animation
2:00  Kiro workflow � spec-to-code story (meta)
2:45  Dogfooding � analyze own repo live
3:15  Impact � before/after metrics
3:45  Close � "Tests ask if it breaks. SpecDrift asks if it's what you agreed to build."
```

### Wow Moment

Juri melihat **kontras 180�** dalam satu layar:

```
LEFT:  Approved Spec � "MUST use JWT auth"
RIGHT: Agent Code  � session-only auth, tests: 12/12 PASS
BOTTOM: SpecDrift   � "CRITICAL DRIFT: auth mechanism mismatch"
```

---

## 8. Strategi Kompetitif

### Crowded Zone (HINDARI)

- Generic AI chatbot
- Todo/task manager
- "AI code reviewer" tanpa angle
- PDF summarizer
- Dashboard ML generic

### Blue Ocean (KITA DI SINI)

- Spec fidelity tooling
- Agent guardrails for **intent** not security
- Pre-ship validation in spec-driven workflow

### Risiko & Mitigasi

| Risiko | Probabilitas | Mitigasi |
|--------|-------------|----------|
| KiroSpecGuard overlap perception | Medium | README section "How SpecDrift differs" |
| Parser terlalu shallow | Medium | Demo dengan sample yang dirancang untuk drift jelas |
| Frontend terlihat AI-generated | High | ATM method � custom palette, asymmetric layout |
| Waktu habis sebelum submit | Medium | MVP scope ketat � 1 killer feature only |
| Juri tidak bisa run | Low | Zero-config demo + sample repos included |

---

## 9. Scope MVP � Non-Negotiable vs Nice-to-Have

### WAJIB (Must Ship)

- [ ] Python engine: parse spec + scan code + drift report + fidelity score
- [ ] Sample repo `naive-agent-repo` dengan 3+ drifts yang jelas
- [ ] CLI `specdrift analyze`
- [ ] FastAPI `/analyze` endpoint
- [ ] Next.js demo page dengan side-by-side
- [ ] `.kiro/specs/` directory
- [ ] README dengan testing instructions
- [ ] Demo video ? 3 menit
- [ ] Dogfooding `--self` command

### NICE-TO-HAVE (Cut jika waktu habis)

- [ ] Three.js hero animation
- [ ] CI badge generator
- [ ] GitHub Action
- [ ] AST-based analysis (v1 = text/pattern matching)
- [ ] Multiple spec format support
- [ ] User upload via web UI

---

## 10. Narasi untuk Submission Form

### Project Title
SpecDrift � Spec Fidelity Guard for Agentic Development

### Short Description (? 250 chars)
Detects when AI agent code passes all tests but diverges from your approved spec. SpecDrift compares requirements to implementation and reports a Spec Fidelity Score � because green CI doesn't mean you shipped what you agreed to build.

### How Kiro Was Used (untuk form)
1. Wrote complete MVP spec in `.kiro/specs/specdrift-mvp.md` before coding
2. Used Kiro spec-to-code to implement Python engine from spec
3. Configured agent hooks for pre-commit SpecDrift self-analysis
4. Steering files enforced Python conventions and test requirements
5. Documented full workflow with conversation screenshots in README

---

## 11. Win Index

| Metrik | Nilai |
|--------|-------|
| 9 Lensa avg | 8.4/10 |
| Rubrik estimasi | ~85/100 |
| Win Index (good execution) | **18�28%** top 3 |
| vs TestTheater | +6�8 poin |
| vs MigrationTrap | +12�16 poin |

Detail: [08-METRIK-KEMENANGAN.md](./08-METRIK-KEMENANGAN.md)

---

*Strategi ini hidup � update setelah setiap milestone build.*
