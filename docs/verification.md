# Verification — silver_line

Run these checks from a clean checkout:

```bash
uv lock --check
uv run python scripts/build_api_docs.py --check
uv run python -m silver_line.artifacts --check
uv run python scripts/gen_formalism_ledger.py --check
uv run python -m pytest -q
```

| Surface | Verified by |
| --- | --- |
| Tests | `uv run python -m pytest -q` |
| API index | `uv run python scripts/build_api_docs.py --check` |
| Fixture reports, snapshots, and envelopes | `uv run python -m silver_line.artifacts --check` |
| Formalism ledger | `uv run python scripts/gen_formalism_ledger.py --check` |
| Manuscript sources | files listed in `docs/manuscript/config.yaml` exist, are non-empty, and contain no unresolved placeholders |
| Documentation | `docs/` pages and local links resolve |
| Versioning | check that `2026.12.29` is consistent across metadata files |

## Expected results

Tests pass and the repository satisfies the required checks of
`docs/repository-standard.md`. The canonical fleet checker lives in
`docxology/template_docxology_public` (`scripts/check_compliance.py --root .`).
Record exact command output when changing results, figures, or manuscript
claims.
