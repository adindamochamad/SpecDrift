# SpecDrift MVP Specification

> Spec file for Kiro spec-driven development.
> This file IS the product spec � SpecDrift will analyze code against THIS document.

---

## Overview

SpecDrift is a spec fidelity analyzer that detects divergence between approved specifications and actual code implementation. It produces a Spec Fidelity Score (0-100%) independent of test pass rate.

---

## REQ-ENG-001: Spec Parser

The engine MUST parse markdown specification files and extract structured requirements.

### Acceptance Criteria
- MUST detect requirements with IDs matching pattern `REQ-XXX` or `## REQ-XXX:`
- MUST extract modal verbs: MUST, SHALL, REQUIRED, PROHIBITED, NOT acceptable
- MUST extract technical keywords from requirement text
- MUST return a list of Requirement objects with id, text, keywords, default severity
- MUST handle empty spec files gracefully with error message

---

## REQ-ENG-002: Codebase Scanner

The engine MUST scan a repository directory and build a searchable index.

### Acceptance Criteria
- MUST walk directory tree recursively
- MUST skip directories: `.git`, `node_modules`, `__pycache__`, `.venv`, `venv`
- MUST read text files with extensions: `.py`, `.js`, `.ts`, `.tsx`, `.php`, `.md`, `.json`, `.yaml`, `.yml`
- MUST build keyword index mapping terms to file paths
- MUST identify test files by path patterns: `test_`, `_test.`, `tests/` directory
- MUST NOT follow symlinks outside repository root

---

## REQ-ENG-003: Drift Detector

The engine MUST compare parsed requirements against codebase evidence and report divergences.

### Acceptance Criteria
- MUST detect when a MUST requirement keyword is absent from codebase
- MUST detect when a PROHIBITED/NOT acceptable pattern IS present in codebase
- MUST assign severity: critical for MUST violations, warning for SHOULD violations
- MUST include confidence score (0.0-1.0) per drift
- MUST reference specific file paths as evidence
- MUST calculate Spec Fidelity Score as weighted percentage of matched requirements

---

## REQ-ENG-004: Test Theater Detection

The engine MUST detect test files that give false confidence.

### Acceptance Criteria
- MUST flag tests containing `assert True` without meaningful assertion
- MUST flag tests where entire function under test is mocked/patched
- MUST flag test files that do not import the module they claim to test
- MUST report test theater as a drift with severity "critical"

---

## REQ-ENG-005: CLI Interface

The engine MUST provide a command-line interface.

### Acceptance Criteria
- MUST support command: `specdrift analyze --spec PATH --repo PATH`
- MUST support output format flag: `--format json|table`
- MUST support self-analysis: `specdrift analyze --self`
- MUST exit code 0 on success, 1 on drift found, 2 on error
- MUST complete analysis of sample repo in under 2 seconds

---

## REQ-ENG-006: API Endpoint

A FastAPI wrapper MUST expose analysis via HTTP.

### Acceptance Criteria
- MUST provide POST `/analyze` endpoint accepting sample identifier
- MUST provide GET `/health` endpoint
- MUST return JSON matching CLI `--format json` output
- MUST respond within 500ms for bundled sample
- MUST enable CORS for web demo origin

---

## REQ-ENG-007: Sample Fixtures

The project MUST include demonstration fixtures.

### Acceptance Criteria
- MUST include `samples/approved-spec/requirements.md` with at least 4 requirements
- MUST include `samples/naive-agent-repo/` with at least 3 deliberate spec violations
- MUST include `samples/golden-report.json` with expected analysis output
- Sample repo MUST demonstrate: auth mechanism mismatch, missing feature, test theater

---

## REQ-ENG-008: Self-Analysis (Dogfooding)

The engine MUST analyze its own repository against this spec file.

### Acceptance Criteria
- `specdrift analyze --self` MUST analyze engine/ against this spec
- Self-analysis fidelity score MUST be calculable and reported
- Target fidelity for submission: >= 80%

---

## REQ-ENG-009: Test Coverage

The engine MUST have automated tests.

### Acceptance Criteria
- MUST use pytest for all engine tests
- MUST achieve >= 80% coverage on parser, scanner, differ modules
- MUST include golden file test comparing output to samples/golden-report.json
- MUST include edge case tests: empty spec, empty repo, malformed markdown

---

## REQ-ENG-010: Documentation

The project MUST include judge-ready documentation.

### Acceptance Criteria
- README MUST include: problem statement, setup, testing instructions, Kiro usage
- README MUST include expected CLI output example
- MUST include architecture diagram
- MUST include `.kiro/` directory with this spec, steering, and hooks

---

## Non-Functional Requirements

- Python 3.11+ for engine
- No external API keys required for core functionality
- MIT license
- All new Python variables: Indonesian names (snake_case)
- All comments: Indonesian language

---

## Implementation Status

> Updated Day 9 — all requirements implemented and verified via `specdrift analyze --self`.

| Requirement | Status | Evidence |
|-------------|--------|----------|
| REQ-ENG-001 Spec Parser | ✅ | `engine/specdrift/parser.py`, 10 tests |
| REQ-ENG-002 Codebase Scanner | ✅ | `engine/specdrift/scanner.py`, 8 tests |
| REQ-ENG-003 Drift Detector | ✅ | `engine/specdrift/differ.py`, 9 tests |
| REQ-ENG-004 Test Theater | ✅ | Heuristics in `differ.py` |
| REQ-ENG-005 CLI Interface | ✅ | `engine/specdrift/cli.py`, exit codes 0/1/2 |
| REQ-ENG-006 API Endpoint | ✅ | `api/app/main.py`, 7 API tests |
| REQ-ENG-007 Sample Fixtures | ✅ | `samples/` directory |
| REQ-ENG-008 Self-Analysis | ✅ | `--self` → **100% fidelity** |
| REQ-ENG-009 Test Coverage | ✅ | 37 tests, 91% total coverage |
| REQ-ENG-010 Documentation | ✅ | README, `.kiro/`, Kiro workflow docs |
