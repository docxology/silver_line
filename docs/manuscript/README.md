# Silver Line manuscript

This directory is the active source for *The Silver Line: A
Memory-and-Succession Instrument*. The numbered files render in this order.

1. [Abstract](00_abstract.md)
2. [Introduction](01_introduction.md)
3. [Method](02_method.md)
4. [Formalism](03b_formalism.md)
5. [Examples](04_examples.md)
6. [Limits](05_limits.md)
7. [Conclusion](06_conclusion.md)

[Configuration](config.yaml) sets the paper identity, generated cover,
geometry, and format selection. Its version must match the package.
Current source citation metadata lives in [CITATION.cff](../../CITATION.cff);
[CITATION.bib](../../CITATION.bib) is retained unchanged as the historical
self-citation byte fixture. The current paper is uncited and renders without a
References section. [references.bib](references.bib) is retained only as
non-empty metadata bibliography for the docxology public-repository standard;
it is not listed in config.yaml `files` and is not rendered.

The formalism declarations generate `data/formalism_claim_ledger.json`.
After a declaration or location change, run
`uv run python scripts/gen_formalism_ledger.py` and
`uv run pytest tests/test_formalism_claim_ledger.py` from the project root.
Use `uv run python scripts/gen_formalism_ledger.py --check` to verify the
tracked ledger without writing.

See the [pinned render workflow](../development.md#render-and-validate-the-manuscript)
and the [manuscript status](MANUSCRIPT_STATUS.md).
