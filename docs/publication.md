# Publication and versioned releases

I release source only after the [development checks](development.md) pass, figures and
formalism ledgers regenerate, reports and envelopes replay, and an independent
read-only audit checks the complete diff against the review packet.

For new development I use a calendar date and increment the same-day revision
for subsequent changes. Synchronize
pyproject.toml, the package version, CITATION.cff, .zenodo.json and the manuscript
configuration. Regenerate version-bearing artifacts, update CHANGELOG.md and
write a dated release packet with current gate results and artifact hashes.
Keep tracked native figures in Source, but do not commit unversioned current
PDF/HTML outputs or their generated local assets. One whole-output packaging
ignore keeps disposable renders out of fresh Source archives while the engine's
authorized stable-local inventory still validates actual local publications.
TeX intermediates, hydrated markdown, logs and transient validation reports
remain outside publication evidence. Preserve historical release packets and
archived metadata at their original versions. Root `CITATION.cff` carries the
development version and repository URL. Its references preserve the verified
DOI and publication date for v0.5.0. Root
`CITATION.bib` is retained unchanged as the historical self-citation byte
fixture and is not current version or DOI metadata. The uncited manuscript
declares no bibliography. Historical release gate receipts under
`docs/releases/*.gates.json` preserve their recorded platform paths
byte-for-byte; the active-surface local-path guard excludes those immutable
packets.

Render PDF and HTML from a clean Source checkout registered under a separate
Git checkout of the [pinned template](development.md#render-and-validate-the-manuscript).
Record the engine commit, commands, output checksums, validation receipt, and
visual inspection. Render and validation failures belong in the release
report. Use the engine as external build tooling.

For source version 0.5.0, cite the verified Zenodo source ZIP:

> Friedman, D. A. (2026). *silver_line* (version 0.5.0) [Software source].
> <https://doi.org/10.5281/zenodo.24124425>

The deposit contains `docxology/silver_line-v0.5.0.zip`. Its 142 files
match the [v0.5.0 Git tag](https://github.com/docxology/silver_line/tree/v0.5.0).
Zenodo catalogs the record as a working paper. The deposited object is the
source ZIP.

The [v0.4.0 archive](https://doi.org/10.5281/zenodo.24069439) is a separate
source ZIP. The [v0.1.0 working paper](https://doi.org/10.5281/zenodo.22833486)
was published on September 18, 2026 and contains one file, the PDF
`silver_line_combined.pdf`.
Keep historical titles and identifiers unchanged. A local metadata assertion is
not external publication evidence. Manual reserve-first publication is an
alternative only with owner authority for the specific object. A RESERVED DOI
is not a published deposit; verify the actual record and authorized contents
before recording a published identifier for that edition/object.

Commit on main, create an annotated vX.Y.Z tag and push main and the tag with
ordinary Git after checking ownership. Verify both remote object identities with
git ls-remote, including the annotated tag's peeled commit. Inspect authenticated
repository hooks immediately before creating a GitHub Release. On November 8,
2026, the owner authorized this campaign with the existing public repositories'
Zenodo hooks left active. Future use requires actual owner authority for that
release and object. Verify each resulting archive's repository, tag, version,
and contents; do not prefill a DOI or amend an immutable tag to insert one
learned afterward. Without explicit archive authority, a Zenodo hook or
inconclusive inspection still blocks the Release.
PyPI, private-source disclosure, and new private-sibling deposit automation
remain unauthorized.
