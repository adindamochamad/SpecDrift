# Design ATM ù Amati, Tiru, Modifikasi

> Stage 2 visual research. **Jangan generate UI sebelum fase ini selesai.**

---

## Fase 1: AMATI ù Referensi Kurasi

### Kriteria Seleksi Referensi Hackathon

- Single-page atau short scroll
- Hero langsung komunikatif (< 3 detik)
- Demo interaktif sebagai centerpiece
- Tidak terlihat template/generic
- Dark atau high-contrast palette (developer tool aesthetic)

### Tabel Komparatif ù 6 Referensi

| # | Nama & URL | Hero (100vh pertama) | Typography | Color Palette | Layout | Motion | Wow Element |
|---|-----------|---------------------|------------|---------------|--------|--------|-------------|
| 1 | **[Linear](https://linear.app)** | Headline minimal + gradient mesh bg | Inter, tight tracking, 600/700 weight | `#5E6AD2` primary, `#0A0A0B` bg | Center hero, asymmetric feature grid | Subtle fade-up on scroll, glow on hover | Gradient mesh background ù premium dev tool feel |
| 2 | **[Vercel](https://vercel.com)** | Bold headline + triangle logo animation | Geist Sans/Mono | `#0070F3` accent, black/white | Center hero, bento grid features | Triangle spin, smooth scroll | Black/white extreme contrast ù instant premium |
| 3 | **[Raycast](https://raycast.com)** | Product screenshot as hero, dark bg | Inter, -0.02em tracking | `#FF6363` accent, `#0D0D0D` bg | Left-aligned hero, product right | Command palette animation | Product UI as hero ù show don't tell |
| 4 | **[Resend](https://resend.com)** | Minimal text + code snippet hero | Inter | `#000000` bg, `#F97316` accent | Asymmetric, generous whitespace | Code typing animation | Code snippet as hero ù dev audience instant connect |
| 5 | **[Stripe Press](https://press.stripe.com)** | Editorial typography, large serif | Serif + sans pairing | Warm cream `#F6F1EB`, `#1A1A2E` text | Magazine layout, offset columns | Parallax scroll, page turn | Editorial feel ù unexpected for dev tool |
| 6 | **[Diagram](https://diagram.com)** | Abstract 3D shapes + single line | Custom sans | Purple `#7C3AED`, dark bg | Center, floating elements | 3D float, pointer parallax | 3D abstract shapes ù visual metaphor for "drift" |

### Rekomendasi Pilihan (Tunggu Konfirmasi User)

**Kombinasi terbaik untuk SpecDrift:**

| Ambil Dari | Elemen | Alasan |
|-----------|--------|--------|
| **Linear** | Gradient mesh hero background | Premium dev tool, subtle motion |
| **Resend** | Code snippet as content panel | Side-by-side spec/code panels natural fit |
| **Diagram** | 3D abstract element (drift metaphor) | Three.js ù spec doc morphing into diverging paths |
| **Vercel** | Bento grid for "How It Works" | Clean 3-step section |
| **Stripe Press** | Typography contrast (serif headline) | Anti AI-generated ù unexpected pairing |

---

## Fase 2: TIRU ù Pattern Extraction

### Design Tokens (Synthesis)

```css
/* === SPECDRIFT DESIGN SYSTEM === */

/* Colors ù custom hex, BUKAN Tailwind default */
--bg-primary:     #0A0A0F;      /* Deep space black */
--bg-secondary:   #12121A;      /* Panel background */
--bg-tertiary:    #1A1A28;      /* Code block bg */
--text-primary:   #E8E8ED;      /* Main text */
--text-secondary: #8B8B9E;      /* Muted text */
--accent-green:   #00DC82;      /* Tests PASS */
--accent-red:     #FF3B30;      /* CRITICAL drift */
--accent-amber:   #FF9500;      /* WARNING drift */
--accent-blue:    #007AFF;      /* Info / links */
--accent-purple:  #7C5CFC;      /* SpecDrift brand */
--gradient-hero:  linear-gradient(135deg, #0A0A0F 0%, #1A1033 50%, #0A0A0F 100%);

/* Typography */
--font-display:   'Instrument Serif', serif;   /* Headlines ù anti-generic */
--font-body:      'Geist Sans', sans-serif;    /* Body text */
--font-mono:      'Geist Mono', monospace;     /* Code panels */

/* Scale */
--text-hero:      clamp(3rem, 8vw, 6rem);
--text-h2:        clamp(1.75rem, 4vw, 2.5rem);
--text-body:      1rem;
--text-code:      0.875rem;

/* Spacing */
--space-section:  clamp(6rem, 15vh, 12rem);
--space-panel:    1.5rem;
--radius-sharp:   4px;           /* Code panels ù sharp */
--radius-soft:    12px;          /* Cards ù soft */
--radius-pill:    999px;         /* Buttons ù pill */

/* Motion */
--ease-out-expo:  cubic-bezier(0.16, 1, 0.3, 1);
--duration-fast:  200ms;
--duration-med:   400ms;
--duration-slow:  800ms;
--stagger:        100ms;
```

### Layout Patterns

| Section | Pattern Source | Implementation |
|---------|---------------|----------------|
| Hero | Linear + Diagram | Full viewport, gradient mesh, 3D element center |
| Demo | Resend | 3-column code panels, monospace, dark bg |
| How It Works | Vercel | Bento grid, 3 cells, icon + title + desc |
| Impact | Stripe Press | Asymmetric 2-column, serif headline |
| Footer | Raycast | Minimal, left-aligned links |

### Typography Pairing

```
Display:  Instrument Serif  ù "Your agent shipped." (italic)
Body:     Geist Sans         ù descriptions, nav
Mono:     Geist Mono         ù spec/code/report panels
```

**Why Instrument Serif:** Unexpected for dev tools. Instant "not AI-generated" signal.

---

## Fase 3: MODIFIKASI ù SpecDrift Synthesis

### Signature Elements

| Element | Description | Anti AI-Generated |
|---------|-------------|-------------------|
| **Drift Line** | Animated SVG line connecting spec text to code text, turning red at divergence point | Custom, purposeful |
| **Fidelity Counter** | Large monospace number animating 0?61 with color shift green?red | Unique to product |
| **Custom Pointer** | Small crosshair on demo section, normal elsewhere | Subtle signature |
| **Loading State** | Scan line sweep (like terminal scan), not spinner | Character |
| **Easter Egg** | Konami code ? fidelity counter shows "42" with Hitchhiker reference | Personality |

### Section Character Map

| Section | Mood | Visual Character |
|---------|------|-----------------|
| Hero | Tension | Dark, dramatic, 3D drift visualization |
| Problem | Concern | Red accent, split screen green/red |
| Demo | Proof | Terminal aesthetic, 3 dark panels |
| How It Works | Clarity | Light bento grid, icons custom |
| Kiro Workflow | Trust | Screenshot gallery, timeline |
| Impact | Relief | Green accent, before/after |
| Footer | Confidence | Minimal, monospace links |

### Three.js Hero ù SpecDriftScene

```
Concept: "Spec Document Drift"

- Central object: wireframe document (spec)
- As implementation progresses (scroll), document splits into two paths
- Left path: stays structured (spec)
- Right path: morphs chaotically (drifted code)
- Particles connect matching sections, break at drift points
- Color: purple (spec) ? red (drift)
- Interaction: pointer parallax, subtle rotation
- Mobile fallback: static SVG of same concept
```

**Libraries:** `@react-three/fiber` + `@react-three/drei` + custom shader (optional)

### Red Flag Checklist ù Anti AI-Generated

```
[ ] Color palette custom hex ù #0A0A0F, #7C5CFC, NOT blue-500
[ ] Typography 3-font: Instrument Serif + Geist Sans + Geist Mono
[ ] Asymmetric layout ù hero left-aligned, demo offset grid
[ ] Section headings dengan voice ù "Your agent shipped." NOT "Welcome to SpecDrift"
[ ] Micro-interactions ù drift line, fidelity counter, scan sweep (?3)
[ ] Loading state custom ù scan line, NOT spinner
[ ] Crosshair pointer effect ù crosshair in demo section
[ ] Visual hierarchy ù serif display + sans body + mono code
[ ] No stock photos ù code panels, 3D abstract, SVG only
[ ] Mix alignment ù left hero, center demo, asymmetric impact
```

### Test Paling Kejam

> Screenshot homepage ? tunjukkan ke 3 developer ? tanya "AI-generated?"
> Target: ?2 dari 3 jawab "tidak" atau "agency quality"

---

## Urutan Build UI

```
1. Design tokens + globals.css
2. Hero section (static first, Three.js later)
3. SideBySideDemo component (centerpiece ù priority)
4. HowItWorks bento grid
5. KiroWorkflow section
6. Impact comparison
7. Three.js hero enhancement
8. Micro-interactions polish
9. Mobile responsive pass
10. Lighthouse audit
```

---

## Lighthouse Targets

| Metric | Target |
|--------|--------|
| Performance | ? 85 |
| Accessibility | ? 90 |
| Best Practices | ? 90 |
| SEO | ? 80 |

**Performance tips:**
- Three.js lazy load below fold
- Static hero fallback for first paint
- Code panel content pre-rendered (not fetched)

---

## Status Fase ATM

| Fase | Status |
|------|--------|
| AMATI ù 6 referensi | ? Selesai |
| TIRU ù Design tokens | ? Selesai |
| MODIFIKASI ù Synthesis | ? Selesai |
| **User pilih 2-3 favorit** | ? Menunggu konfirmasi |
| Build UI | ? Belum mulai |

### Konfirmasi User

Balas dengan preferensi, contoh:
- `"Linear + Resend + Diagram"` ? lanjut build
- `"Skip Three.js, fokus demo panel"` ? adjust scope
