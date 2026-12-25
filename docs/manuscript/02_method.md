# Method

A succession reading is staged. Intake first: each declared item is
normalized, and malformed content is set aside with a note rather than
crashing or being repaired into a fabricated value. Evaluation second:
keepsakes whose tags intersect the item's tags are matched, and each
matched keepsake's required evidence labels are split into present and
missing. Applicable entrustment requirements also require a nonblank
declared custodian. A lapse-eligible requirement with missing labels reads
NEEDS_PROVISION: eligible but not yet declared, not a retention defect.
Silence is never narrated as a decision.

![The keepsake roster, one sorted row per entry.](../../output/figures/silver_registry.svg){#fig:silver-registry fig-alt="silver_line keepsake registry: one sorted row per keepsake naming its kind, evidence count, and may-lapse flag."}

![The evidence-label surface a successor could inspect, per keepsake.](../../output/figures/silver_evidence_labels.svg){#fig:silver-evidence-labels fig-alt="silver_line required evidence labels: one sorted row per keepsake listing its required evidence labels."}

![The reviewed tag vocabulary next to what the declaration actually uses.](../../output/figures/silver_tag_vocabulary.svg){#fig:silver-tag-vocabulary fig-alt="silver_line tag vocabulary: one row per reviewed tag marked used or unused by the declaration."}

The keepsake roster in [@fig:silver-registry] is the reviewed declaration read against each item. The evidence-label surface in [@fig:silver-evidence-labels] and the reviewed tag vocabulary in [@fig:silver-tag-vocabulary] show the interfaces a reading exposes; they are reading aids over the registry, not evidence that any declared label names something real.

An explicit release supplies the subject ID, exact item ID, declarer,
declaration date and source reference. Its subject must match the explicit
reading subject. When applicable lapse policy permits it, the item reads
DECLARED_RELEASE for non-restraint requirements. Restraint acknowledgments
remain required. I check that the declaration is internally scoped and dated;
I do not verify authority, acceptance or consent. Nothing here authorizes
disclosure, destruction or transfer.

The caller supplies the ISO review date; omitted dates are explicitly UNDATED.
The report binds the subject, item-linked findings and notes, registry content
and version, evaluator version, normalized declaration digest and original
source digest. Accepted, rejected and unmatched counts qualify the scope.
I sort scan sets before emission; required-evidence tuples retain their
declared sequence. Content-addressed reports and snapshots support exact replay.
A duplicate item identity rejects the whole scan before unusable declarations
are discarded; an omitted ID receives a deterministic content-derived identity,
and a collision between that effective ID and an explicit ID also rejects the
whole scan. An unsupported non-empty scan input counts as rejected and reads
PARTIAL rather than EMPTY. Rejection notes preserve valid supplied IDs, and
conflicting declarations use canonical content to break identity ties before
digesting.

Before original-source hashing, a native text codec represents surrogate code
units as integer arrays. Valid Unicode scalar text keeps its canonical bytes.
Intake rejects malformed descriptions and IDs, drops malformed labels, exposes
malformed custodians as gaps, and keeps malformed release declarations visible
as NEEDS_REWORK rather than treating them as absent. Safe original source and
fixture snapshots retain rejected declarations for full replay; normalized
accepted rows alone cannot reproduce rejection notes, counts or source identity.
