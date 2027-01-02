# Silver Line interfaces

The generated symbol index is [index.md](index.md); regenerate it with
`python scripts/build_api_docs.py --write` and verify with `--check`.

Use `silver_line` to read a declared succession picture and retain its
evidence for replay. Start with [a dated reading](../usage.md) and follow the
[claim boundaries](../claim_boundaries.md) when interpreting its verdict.
Runtime evaluation uses the Python standard library and requires no sibling
checkout.

## Public package

The [package initializer](../../src/silver_line/__init__.py) defines these
exports.

| Area | Public names and contract |
| --- | --- |
| Evaluate | [`read_succession` and `read_succession_with_findings`](../../src/silver_line/evaluator.py) take a native scan, an optional keepsake tuple, and keyword-only `evaluated_as_of` and `subject_id`. The first returns a `SuccessionVerdict`. The second returns the verdict and its findings tuple. Use an explicit subject ID and canonical `YYYY-MM-DD` review date for co-registration. Invalid dates or subject IDs raise `ValueError`. An unscorable registry produces a `NEEDS_REWORK` verdict. |
| Intake | [`normalize_item` and `intake`](../../src/silver_line/intake.py) expose preliminary intake. `normalize_item(raw)` returns a normalized item or `None` plus a list of notes. `intake(raw_items)` accepts one item or a finite list, tuple, set, or frozenset and returns item and note tuples. Use the evaluation functions for complete scan identity, matching, and release checks. |
| Records | [`SuccessionItem`, `ReleaseDeclaration`, `IntakeNote`, `ProvisionFinding`, and `SuccessionVerdict`](../../src/silver_line/records.py) are frozen dataclasses. An item carries description, custodian, frozen tag and evidence sets, optional stable ID, and optional release declaration. A release names a subject, item, declarer, declaration date, and source reference. Notes document intake and findings report item/keepsake provision. A verdict also carries scope, counts, and provenance markers. |
| Enumerations | [`KeepKind`, `IntakeDisposition`, `ProvisionStatus`, and `VerdictStatus`](../../src/silver_line/enums.py) represent registry kinds, intake disposition, per-finding outcomes, and overall outcomes. `OUTSIDE_SCOPE` belongs to the overall verdict. |
| Registry | [`SILVER_KEEPSAKES`, `KEEPSAKE_TAG_VOCABULARY`, and `registry_ids`](../../src/silver_line/registry.py) expose the built-in keepsake tuple, the reviewed tag vocabulary, and built-in IDs in declaration order. See [registry extension constraints](../extensibility.md) for custom keepsake tuples. |
| Canonical reports | [`canonical_registry`, `registry_digest`, `canonical_verdict`, and `verdict_digest`](../../src/silver_line/serialization.py) serialize the registry and current verdict to stable JSON text and compute SHA-256 digests over their exact UTF-8 bytes. `canonical_verdict` produces `silver.verdict/3.0`. |
| Source replay | [`SOURCE_CODEC`, `canonical_source`, and `restore_source`](../../src/silver_line/snapshots.py) identify the codec, write versioned original-source JSON text, and decode a JSON-decoded snapshot into its native representation. The [report schema](../report-schema.md) explains supported values, root scan identity and historical producer requirements. |
| Instrument metadata | [`QUESTION`, `JOB`, and `MUST_NOT_BECOME`](../../src/silver_line/__init__.py) identify the instrument's question, role and boundary. [`__version__`](../../src/silver_line/version.py) identifies the distribution. Reports record the evaluator and registry revisions separately. |

For portable calls, pass ordinary supported containers and explicit item IDs.
The [input and replay contract](../development.md#input-and-replay-contract)
details rejected items, duplicate IDs, and Unicode handling. The
[release contract](../report-schema.md#current-release-contract) explains how
a declaration is matched and which review obligations remain.

## Figure package

The [`silver_line.figures` initializer](../../src/silver_line/figures/__init__.py)
exports `FIGURES`, the mapping from registered names to SVG builders,
`build_figure(name, output_dir)`, which writes one SVG or raises `KeyError`
for an unknown name, and `build_all(output_dir)`, which returns generated
SVG paths in figure-name order. `figure_registry()` returns accessibility
and cover metadata. The [figure script](../../scripts/build_figures.py) also
rasterizes the cover with `rsvg-convert` and writes the registry JSON under
`output/figures/`.

## Fixture artifacts and replay

These interfaces live in [`silver_line.artifacts`](../../src/silver_line/artifacts.py).
Use [the report schema](../report-schema.md) for the native records.

| Interface | Inputs and result |
| --- | --- |
| `fixture_items(fixture)` | Admit an ordinary JSON-decoded fixture dictionary and return a tuple of native items. Item tags and evidence use JSON arrays. The release may be omitted, null, or a dictionary with exactly the `ReleaseDeclaration` fields. |
| `artifact_payloads(fixture)` | Read the fixture items with its supplied `review_date` and `subject_id`. Return the envelope and a mapping from relative report/snapshot paths to serialized text. The snapshots represent the fixture, the original fixture-derived scan before evaluator normalization, normalized items, and the registry. This function writes no files. |
| `build_envelope(verdict, source_refs)`, `validate_envelope(envelope, verdict, source_refs)` | Build the envelope from a verdict with an explicit subject, review date, and registry identity. References use `sha256:<digest>:data/snapshots/<digest>.json` and must include paths for the verdict's `registry_digest`, `source_digest`, and `declaration_digest`. Validation compares the supplied mapping with the regenerated envelope. Both functions operate on the supplied values and do not open the referenced files. |
| `build_artifacts(root, *, check=False)` | Use the JSON files directly under `data/fixtures/` and return the sorted relative paths of the expected artifacts. Both modes reject an empty fixture set and any entry matching `data/envelopes/*.json` without the same filename under `data/fixtures/`. The scan ignores non-JSON files and nested entries. Write mode verifies matching content at existing report and snapshot addresses before writing, then completes immutable artifacts before updating envelopes. Check mode compares regenerated UTF-8 text without writing. It leaves unrelated reports and snapshots outside the replay check. |

For replay, pass the JSON-decoded snapshot to `restore_source`. A restored
fixture dictionary goes to `fixture_items`. Pass a restored native original
scan directly to `read_succession` with the report's subject, date, and
registry. See [the report schema](../report-schema.md) for full replay.

From a prepared source checkout, `python -m silver_line.artifacts` writes
the generated reports, snapshots, and envelopes. Add `--check` for a
read-only comparison. The comparison uses text reads that normalize line
endings, so LF and CRLF representations can compare equal. Use the
[publication procedure](../publication.md) for checks on exact artifact bytes.

## Internal and cross-repository boundaries

- [Validation](../../src/silver_line/validation.py) checks the date and
  registry shape. [Invariants](../../src/silver_line/invariants.py)
  applies the shared admission check before registry-wide semantic checks.
  The module-local [`Keepsake` record](../../src/silver_line/records.py)
  represents a registry rule.
- [Formalism](../../src/silver_line/formalism.py) scans the manuscript through
  [the ledger script](../../scripts/gen_formalism_ledger.py) to derive the
  formalism ledger; pass `--check` to compare without writing. Use
  [the manuscript instructions](../manuscript/AGENTS.md) to maintain it.
- The delivered envelopes use `line.report-envelope/1.0`. Consumers read the
  native report schema and keep its subject, scope, and source identities.
  This repository prepares its local [binding and envelope artifacts](../standalone.md).
  The lines remain separate in [the Line Set](../../README.md#the-line-set).

The [source map](../../src/silver_line/README.md) lists the package modules.
The [development guide](../development.md) documents the test, generation,
and pinned Template render commands.
