# UI Polish — Top 5 Referensi SpecDrift

> Checkpoint polish UI/UX. **Amati → Tiru → Modifikasi** untuk tema: developer tool, code analysis, spec fidelity, dark premium.

---

## Top 5 Kurasi (Tema Sesuai SpecDrift)

| # | Site | Kenapa Relevan | Pattern Kunci untuk SpecDrift |
|---|------|----------------|------------------------------|
| 1 | **[Linear](https://linear.app)** | Gold standard dev-tool aesthetic | Gradient mesh hero, fade-up scroll, purple accent glow, asymmetric layout |
| 2 | **[Raycast](https://raycast.com)** | Product-as-hero, command-palette DNA | Surface ladder (#07080a→#121212), hairline borders, glass stats bar, no drop shadows |
| 3 | **[Semgrep](https://semgrep.dev)** | **Closest product analog** — code security analysis | Findings UI, severity badges, actionable drift cards, trust-before-demo |
| 4 | **[Resend](https://resend.com)** | Code-first hero, dev audience instant connect | Code panel as content hero, minimal copy, monospace prominence |
| 5 | **[Vercel](https://vercel.com)** | Bento grid, Geist typography, extreme contrast | Asymmetric bento, black/white CTA, section rhythm, grid backgrounds |

---

## Pattern Extraction per Site

### 1. Linear
- **Hero:** Headline kiri, visual kanan, gradient mesh animasi halus
- **Motion:** `cubic-bezier(0.16, 1, 0.3, 1)` fade-up on scroll
- **Color:** Single accent purple, depth via gradient bukan shadow
- **→ SpecDrift:** Hero mesh sudah ada; tambah scroll reveal + glow hover bento

### 2. Raycast
- **Surface ladder:** 4 level elevation tanpa box-shadow
- **Border:** 1px hairline `rgba(255,255,255,0.06)` konsisten
- **Chrome:** Window traffic lights, command-palette card style
- **→ SpecDrift:** Demo panel dapat window chrome; stats bar jadi glass card

### 3. Semgrep
- **Positioning:** "Catch before ship" — mirror SpecDrift "catch before merge"
- **Findings UI:** Severity left-border, confidence %, file paths monospace
- **Trust:** Problem statement sebelum product demo
- **→ SpecDrift:** Problem strip + drift cards sudah mirip; polish severity hierarchy

### 4. Resend
- **Hero:** Code snippet = instant dev credibility
- **Whitespace:** Generous, copy minimal
- **→ SpecDrift:** Demo section = centerpiece; kurangi noise di sekitar demo

### 5. Vercel
- **Bento:** Asymmetric grid, satu cell featured lebih besar
- **Typography:** Geist Sans body + Geist Mono code (sudah dipakai)
- **CTA:** High contrast pill, satu primary action per section
- **→ SpecDrift:** Bento asymmetric; single CTA "Run SpecDrift" prominent

---

## Modifikasi — Synthesis SpecDrift

| Elemen | Sumber | Implementasi |
|--------|--------|--------------|
| Surface ladder | Raycast | `--surface-0` s/d `--surface-3` |
| Sticky nav blur | Linear | `backdrop-filter: blur(12px)` |
| Problem strip | Semgrep | Alert bar sebelum demo |
| Demo window chrome | Raycast | Traffic lights + title bar |
| Glass stats card | Raycast | Hero stats dalam frosted panel |
| Asymmetric bento | Vercel | Parse card span 2 kolom |
| Scroll reveal | Linear | Intersection Observer fade-up |
| Noise texture | Linear/Vercel | SVG grain overlay subtle |
| Trust strip | Semgrep | "Static analysis · No API keys · MIT" |
| Code panel depth | Resend | Inner shadow + line accent |

---

## Anti-Pattern (Jangan Tiru)

- ❌ Generic AI purple gradient tanpa purpose
- ❌ Stock photos / ilustrasi orang
- ❌ Spinner loading (pakai scan line — sudah ada)
- ❌ Center-aligned everything (asymmetric = premium)
- ❌ Multiple competing CTAs per section

---

## Status Polish

| Item | Status |
|------|--------|
| Surface ladder tokens | ✅ |
| Sticky blurred header | ✅ |
| Problem alert strip | ✅ |
| Demo window chrome | ✅ |
| Glass hero stats | ✅ |
| Asymmetric bento | ✅ |
| Scroll reveal | ✅ |
| Trust strip | ✅ |
| Noise overlay | ✅ |
