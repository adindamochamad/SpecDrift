# SpecDrift Engine

Python core — parser, scanner, differ, dan CLI.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Tests

```bash
pytest tests/ -v
```

## CLI

```bash
# Sample demo (expected: exit 1, Fidelity 61%, 3 CRITICAL)
specdrift analyze \
  --spec ../samples/approved-spec/requirements.md \
  --repo ../samples/naive-agent-repo

# JSON output
specdrift analyze --spec ... --repo ... --format json

# Dogfooding — engine vs MVP spec (target >= 80%)
specdrift analyze --self
```

## Coverage

```bash
python -m coverage run -m pytest tests/ -q
python -m coverage report --include='specdrift/parser.py,specdrift/scanner.py,specdrift/differ.py'
```
