# Submission Checklist � Ready, Spec, Ship Hackathon

> Centang setiap item sebelum submit Google Form.
> Deadline: **23 Agustus 2026, 23:59 UTC**

---

## A. Eligibility

- [ ] Usia 18+ (usia dewasa Indonesia)
- [ ] Bukan karyawan Trivial Business Limited, AWS, Kiro, atau afiliasi
- [ ] Warga Indonesia (tidak terkena restricted countries)
- [ ] Solo participant
- [ ] Proyek dibuat selama Competition Period (8�23 Agustus 2026)
- [ ] Tidak ada konflik kepentingan dengan Host/Sponsor

---

## B. Repository Requirements

- [ ] Public GitHub repository
- [ ] Open source license (MIT recommended)
- [ ] **`.kiro/` directory present and committed**
- [ ] `.kiro/specs/` � substantive spec file(s)
- [ ] Complete README with:
  - [ ] Project description
  - [ ] How Kiro was used
  - [ ] Setup instructions
  - [ ] Testing instructions
  - [ ] Architecture overview
- [ ] Working demo or test build
- [ ] No secrets in repo (.env in .gitignore)
- [ ] Dependency manifests (pyproject.toml, package.json)

---

## C. Kiro Usage (20 poin)

- [x] `.kiro/specs/specdrift-mvp.md` � MVP specification
- [x] `.kiro/steering/product.md` � coding conventions
- [x] `.kiro/hooks/pre-commit.md` � agent hook config
- [x] README section "How Kiro Was Used" � complete with table
- [x] `docs/05-KIRO-WORKFLOW.md` � detailed workflow
- [x] Min 5 Kiro screenshots in `docs/assets/` (14 total)
- [ ] Demo video shows Kiro workflow (≥ 30 detik)
- [x] Dogfooding story documented

---

## D. Application Quality (40 poin)

- [x] CLI `specdrift analyze` works on fresh clone
- [x] `--self` command works (dogfooding)
- [x] Sample repo `naive-agent-repo` included
- [x] Expected drift report matches golden file
- [x] Web demo accessible at live URL
- [x] "Run SpecDrift" button works (< 3 sec)
- [x] Side-by-side demo shows spec vs code vs report
- [x] API `/analyze` endpoint works
- [x] No hardcoded/fake demo results
- [x] Works without API keys or payment

---

## E. Documentation (20 poin)

- [x] README testing instructions verified on clean machine
- [x] `./scripts/demo.sh` one-command demo works
- [x] Architecture diagram present
- [x] API documentation (OpenAPI /docs)
- [x] Expected output examples in README
- [x] Troubleshooting section
- [ ] All placeholder URLs replaced with real URLs

---

## F. Demo Video

- [ ] Uploaded to YouTube (unlisted OK)
- [ ] Duration ? 3 minutes
- [ ] Shows working application
- [ ] Explains how Kiro was used
- [ ] Shows side-by-side wow moment
- [ ] Clear audio
- [ ] Includes live URL at end

---

## G. Presentation (5 poin)

- [ ] Video quality good (1080p recommended)
- [ ] Pacing: hook in first 10 seconds
- [ ] Wow moment at 45�90 seconds
- [ ] Professional but not overproduced

---

## H. Innovation & Potential (15 poin)

- [ ] Novel concept clearly explained
- [ ] Scalability story (CI plugin, GitHub Action roadmap)
- [ ] Real-world value demonstrated
- [ ] Not a ChatGPT wrapper

---

## I. Google Form Submission

- [ ] Repository URL
- [ ] Demo video URL
- [ ] Project title: "SpecDrift � Spec Fidelity Guard for Agentic Development"
- [ ] Short description (? 250 chars)
- [ ] How Kiro was used (detailed paragraph)
- [ ] Submitted before deadline

### URLs to Submit

| Field | URL |
|-------|-----|
| Repository | https://github.com/adindamochamad/SpecDrift |
| Demo Video | `[VIDEO_URL]` |
| Live Demo | `[LIVE_URL]` |

---

## J. Anti AI-Generated Checklist (Design)

- [ ] Custom hex colors (not Tailwind defaults)
- [ ] 2-3 font pairing (Instrument Serif + Geist)
- [ ] Asymmetric layout element
- [ ] Custom loading state (scan line)
- [ ] Micro-interactions ? 3
- [ ] Copywriting with voice (not "Welcome to...")
- [ ] No stock photos
- [ ] Screenshot incognito test passed

---

## K. Fresh Clone Test (Critical)

Simulate judge experience:

```bash
# 1. Clone
git clone https://github.com/adindamochamad/SpecDrift && cd SpecDrift

# 2. Engine
cd engine && pip install -e ".[dev]" && pytest -v

# 3. CLI
specdrift analyze \
  --spec ../samples/approved-spec/requirements.md \
  --repo ../samples/naive-agent-repo

# 4. Demo script
cd .. && ./scripts/demo.sh

# 5. Web (optional for judges)
cd web && npm install && npm run dev
```

- [ ] All steps complete without errors
- [ ] No undocumented prerequisites
- [ ] Total setup time < 10 minutes

---

## L. Final Pre-Submit

- [ ] All `[PLACEHOLDER]` URLs replaced
- [ ] HACKATHON-STATUS.md updated
- [ ] Last commit pushed to GitHub
- [ ] Video link accessible (unlisted, not private)
- [ ] Double-check deadline timezone (UTC)

---

## Submission Form Link

[Google Form](https://codingagents.fyi/hackathon/kiro/) � click "Open Submission Form"

---

*Print this checklist. Check every box. Submit with confidence.*
