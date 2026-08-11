# Demo Video Script � SpecDrift

> **Target duration:** 2 menit 50 detik (buffer 10 detik under 3 min limit)
> **Tone:** Confident, concise, developer-to-developer
> **Language:** English (international judges)

---

## Pre-Recording Setup

| Item | Setting |
|------|---------|
| Screen resolution | 1920�1080 |
| Browser | Chrome incognito (clean) |
| Terminal | Dark theme, font 14pt |
| Editor chrome | Hide or use highlight tool |
| Audio | External mic if available, quiet room |
| Tabs ready | Live demo URL, terminal, Kiro screenshots |

---

## Script

### [0:00 � 0:10] HOOK

**Visual:** Black screen ? terminal showing green text: `Tests: 12/12 PASS ?`

**Voiceover:**
> "Your CI is green. All tests pass. Ready to ship?"

**Visual:** Red text fades in below: `Spec Fidelity: 61%`

**Voiceover:**
> "But does your code actually match the spec you approved?"

---

### [0:10 � 0:20] PROBLEM

**Visual:** Split screen � left: spec document, right: code file. Highlight mismatch.

**Voiceover:**
> "When AI agents implement your specs, they can produce code that passes every test � while completely ignoring what you agreed to build."

---

### [0:20 � 0:30] INTRODUCTION

**Visual:** SpecDrift logo + tagline appears. Transition to live demo website.

**Voiceover:**
> "Meet SpecDrift � the spec fidelity guard for agentic development."

---

### [0:30 � 0:50] SIDE-BY-SIDE SETUP

**Visual:** Demo page � three panels visible. Point pointer to spec panel.

**Voiceover:**
> "Your spec says: implement JWT authentication with refresh tokens."

**Visual:** Pointer moves to code panel � shows session-based auth.

**Voiceover:**
> "Your agent built session-based auth instead."

**Visual:** Pointer moves to test panel � `12/12 PASS`.

**Voiceover:**
> "And all twelve tests pass."

**Visual:** Pause. Beat of silence.

---

### [0:50 � 1:10] WOW MOMENT ?

**Visual:** Click "Run SpecDrift" button. Scan animation. Fidelity counter: 0 ? 61. Three CRITICAL drifts pulse red sequentially.

**Voiceover:**
> "SpecDrift catches what CI can't. Three critical drifts. Spec fidelity: sixty-one percent. Would you ship this?"

**Visual:** Hold on drift report for 3 seconds.

---

### [1:10 � 1:30] LIVE DEMO

**Visual:** Full analysis completes. Scroll through drift details.

**Voiceover:**
> "SpecDrift parses your approved specification, scans the codebase, and reports exactly where implementation diverges from intent � with a fidelity score from zero to one hundred."

---

### [1:30 � 1:50] HOW IT WORKS

**Visual:** Scroll to "How It Works" � 3-step bento grid animates in.

**Voiceover:**
> "Three steps. Parse requirements from your spec. Scan the codebase for evidence. Report divergences with severity scoring."

---

### [1:50 � 2:10] KIRO WORKFLOW

**Visual:** Kiro workflow section � screenshots of `.kiro/specs/`, spec-to-code, agent hooks.

**Voiceover:**
> "SpecDrift was built spec-first using Kiro. I wrote the complete MVP specification before any code, used spec-to-code to generate the engine, and configured agent hooks for pre-commit self-analysis. This project is a meta-demonstration of spec-driven development."

---

### [2:10 � 2:30] DOGFOODING

**Visual:** Terminal � run `specdrift analyze --self`. Output shows fidelity 94%.

**Voiceover:**
> "We practice what we preach. SpecDrift analyzes its own repository against its own spec � and we caught drifts during development before they shipped."

---

### [2:30 � 2:50] CLOSE

**Visual:** Logo centered. URL appears below. Tagline.

**Voiceover:**
> "SpecDrift. Tests ask if it breaks. We ask if it's what you agreed to build. Try it at [LIVE_URL]. Open source on GitHub."

**Visual:** Fade to black.

---

## Recording Notes

| Section | Tip |
|---------|-----|
| Hook | Record 3 takes � pick most dramatic pause |
| Wow moment | Pre-run demo once to ensure smooth animation |
| Kiro section | Have screenshots open in separate window |
| Dogfooding | Pre-run `--self` to ensure good output |
| Close | Display URL for 5 full seconds |

---

## B-Roll Shots (Optional Insert)

| Shot | Use |
|------|-----|
| CLI running in terminal | Technical credibility |
| `.kiro/specs/` file open in Kiro IDE | Kiro usage proof |
| Git commit blocked by hook | Agent hooks demo |
| Mobile responsive view | Completeness signal |

---

## YouTube Upload Settings

| Setting | Value |
|---------|-------|
| Title | SpecDrift � Spec Fidelity Guard for Agentic Development \| Kiro Hackathon 2026 |
| Visibility | Unlisted |
| Category | Science & Technology |
| Tags | SpecDrift, Kiro, hackathon, spec-driven, agentic coding, AI development |
| Thumbnail | Custom � dark bg, fidelity counter "61%", SpecDrift logo |

---

## Timing Checkpoints

| Time | Must Be At |
|------|-----------|
| 0:30 | Demo page visible |
| 0:50 | "Run SpecDrift" clicked |
| 1:10 | Drift report fully visible |
| 1:50 | Kiro screenshots showing |
| 2:30 | Closing URL visible |
| 2:50 | END (max 3:00) |

---

## Post-Production Checklist

- [ ] Total duration ? 3:00
- [ ] Audio levels consistent
- [ ] No long pauses (> 2 sec)
- [ ] Text readable at 1080p
- [ ] URL visible and correct
- [ ] Background music (optional, low volume)
- [ ] Export 1080p MP4
