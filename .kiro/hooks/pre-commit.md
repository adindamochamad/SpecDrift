# Pre-Commit Hook: SpecDrift Self-Analysis

> Agent hook configuration for Kiro.
> Runs SpecDrift against the project's own spec before allowing commits.

---

## Trigger

- **Event:** Before git commit
- **Scope:** All commits to main branch

---

## Action

```bash
cd engine && specdrift analyze --self --format json
```

---

## Threshold

- **Pass:** `fidelity_score >= 80`
- **Fail:** Block commit, display drift report

---

## On Failure

```
? SPECDRIFT PRE-COMMIT CHECK FAILED

Spec Fidelity: 72% (threshold: 80%)

Drifts found:
  CRITICAL  REQ-ENG-003  Missing drift detection for PROHIBITED patterns
  WARNING   REQ-ENG-009  Test coverage below 80%

Fix drifts before committing, or update spec if requirements changed intentionally.

Run: specdrift analyze --self --format table
```

---

## On Success

```
? SpecDrift self-check passed — Fidelity: 94%
```

---

## Bypass (Emergency Only)

```bash
git commit --no-verify
```

Use only when spec was intentionally updated and self-analysis not yet re-run.

---

## Kiro Integration

When using Kiro agent hooks:
1. Kiro reads this hook definition
2. Before any commit suggestion, Kiro runs self-analysis
3. If drift found, Kiro suggests fixes before proceeding
4. Developer reviews and approves fix or spec update

---

## Expected Workflow

```
Developer writes code
  ? Kiro suggests commit
  ? Hook runs specdrift analyze --self
  ? Fidelity >= 80%? ? Commit allowed
  ? Fidelity < 80%?  ? Show drifts, suggest fixes
  ? Developer fixes or updates spec
  ? Re-run until passing
  ? Commit
```
