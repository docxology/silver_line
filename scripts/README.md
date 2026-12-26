# scripts

Thin orchestrators only: path bootstrap plus a delegated call into a
`src/silver_line/` entrypoint. All figure, registry, and derivation logic
lives in the package, where it is importable and testable. The thin-orchestrator
contract for this directory is stated in `AGENTS.md`.

## Inventory

| Script | Purpose | Delegates to | Run command |
|---|---|---|---|
| `build_api_docs.py` | Write or check the generated `docs/api/index.md` public symbol index | `silver_line.apidocs`: `write_api_index`, `check_api_index` | `uv run python scripts/build_api_docs.py --write` (`--check` to verify) |
| `build_figures.py` | Build every registered figure (SVG plus cover PNG) into `output/figures/` and write `figure_registry.json` | `silver_line.figures.build`: `build_all`, `figure_registry`, `rasterize_cover` | `uv run python scripts/build_figures.py` |
| `gen_formalism_ledger.py` | Derive `data/formalism_claim_ledger.json` from the manuscript's `:::` formalism blocks and the live package constants, or verify it without writing with `--check` | `silver_line.formalism`: `generate` | `uv run python scripts/gen_formalism_ledger.py` (`--check` to verify) |

## Outputs

- `build_api_docs.py` → `docs/api/index.md` (generated; never hand-edit)
- `build_figures.py` → `output/figures/*.svg`, `output/figures/silver_line_cover.png`,
  `output/figures/figure_registry.json`
- `gen_formalism_ledger.py` → `data/formalism_claim_ledger.json` (generated; never hand-edit)

Adding a script: keep it a thin orchestrator (see `AGENTS.md`), then add a row
to the inventory table here and in `AGENTS.md`.
