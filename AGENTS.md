# AGENTS.md — silver_line

## Working contract

- Standalone: install, test, check, and build figures without sibling line
  checkouts. Envelope tests use the frozen schema when no sibling schema is
  available. The manuscript uses the [pinned Template workflow](docs/development.md#render-and-validate-the-manuscript).
- Pure standard library at runtime. Dev deps: pytest, pytest-cov, ruff.
- No mocking framework anywhere (`tests/test_no_mocks.py` enforces).
- Fail closed on empty scan sets; set aside unknown input with notes.
- Sort before emit; no iteration order reaches a reading or digest.
- Never modify sibling line projects, line_set, or witness_register. This
  repo only PREPARES `data/binding_declaration.json` and `data/envelopes/`.
- Underclaim, first person: `data/claim_ledger.yaml` is the register of record;
  `docs/claim_boundaries.md` is its prose companion. Derive numbers and digests.

## Verify commands

```
uv lock --check
uv sync --locked
uv run ruff check src tests scripts
uv run ruff format --check src tests scripts
uv tool run ty==0.0.90 check src
uv run python -m silver_line.artifacts --check
uv run pytest tests/ --cov=src --cov-report=term   # cov >= 90
uv run python scripts/build_figures.py
uv run python scripts/gen_formalism_ledger.py
uv run pytest tests/test_formalism_claim_ledger.py
```

## Layout

The [source map](src/silver_line/README.md) lists implementation modules.
The [API guide](docs/api/README.md) tracks exported names and artifact contracts.
The [tests](tests/README.md) cover native readings, no mocks, and envelope
field-set parity. [Data](data/README.md) holds the ledgers, envelopes, and
binding. The [manuscript](docs/manuscript/README.md) holds the formalism blocks
and points to their verification commands.
