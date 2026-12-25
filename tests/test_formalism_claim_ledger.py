"""Bind data/formalism_claim_ledger.json to the manuscript and the package.

Nothing is asserted that was not first executed: the declared labels are
parsed from the real manuscript, and the constant row is re-derived from the
live package. Negative controls prove each gate can fail.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from silver_line.registry import SILVER_KEEPSAKES
from silver_line.serialization import registry_digest

ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT = ROOT / "docs" / "manuscript"
FORMALISM = MANUSCRIPT / "03b_formalism.md"
LEDGER = ROOT / "data" / "formalism_claim_ledger.json"

_BLOCK = re.compile(r"^::: \{\.(?P<kind>[a-z]+)(?P<attrs>[^}]*)\}\s*$", re.M)
_LABEL = re.compile(r"#([a-z]+:[a-z0-9-]+)")
_REFERENCE = re.compile(r"\[@((?:def|prop|thm|lem|cor|rem|ax|clm|ex):[a-z0-9-]+)\]")


def _declared_blocks() -> dict[str, str]:
    blocks: dict[str, str] = {}
    for match in _BLOCK.finditer(FORMALISM.read_text(encoding="utf-8")):
        label = _LABEL.search(match.group("attrs"))
        if label:
            blocks[label.group(1)] = match.group("kind")
    return blocks


def _declared_labels() -> set[str]:
    return set(_declared_blocks())


def _referenced_labels() -> set[str]:
    refs: set[str] = set()
    for path in sorted(MANUSCRIPT.glob("*.md")):
        if path.name == "preamble.md":
            continue
        refs.update(_REFERENCE.findall(path.read_text(encoding="utf-8")))
    return refs


def _ledger() -> dict:
    return json.loads(LEDGER.read_text(encoding="utf-8"))


def _derived_claim_id(label: str) -> str:
    prefix, name = label.split(":", 1)
    return f"{prefix}_{name.replace('-', '_')}"


def _check_claim_identity(ledger: dict) -> None:
    claim_ids = [row["claim_id"] for row in ledger["claims"]]
    assert len(claim_ids) == len(set(claim_ids)), "claim_id values must be unique"
    blocks = _declared_blocks()
    assert blocks, "no formalism blocks declared; this gate would be vacuous"
    for row in ledger["claims"]:
        if row["kind"] != "citation":
            continue
        label = row["value"]
        assert label in blocks, label
        assert row["claim_id"] == _derived_claim_id(label), (
            f"claim_id must derive from full label {label}: {row['claim_id']}"
        )
        assert f": {blocks[label]} block" in row["source"], (
            f"source must name the {blocks[label]} block for {label}"
        )


def test_every_declared_label_is_in_the_ledger() -> None:
    ledger = _ledger()
    citations = {row["value"] for row in ledger["claims"] if row["kind"] == "citation"}
    declared = _declared_labels()
    assert declared, "no labels declared; this gate would be vacuous"
    assert citations == declared, sorted(citations ^ declared)


def test_every_referenced_label_is_declared() -> None:
    declared = _declared_labels()
    referenced = _referenced_labels()
    assert referenced, "no references; this gate would be vacuous"
    assert referenced <= declared, sorted(referenced - declared)


def test_constant_row_matches_the_live_package() -> None:
    ledger = _ledger()
    constants = {
        row["claim_id"]: row["value"]
        for row in ledger["claims"]
        if row["kind"] == "constant"
    }
    assert "const_registry_digest" in constants
    assert constants["const_registry_digest"] == registry_digest(SILVER_KEEPSAKES)


def test_ledger_boundary_is_declared() -> None:
    ledger = _ledger()
    assert ledger["boundary"]
    assert ledger["schema_version"] == "1.0"


def test_claim_ids_derive_from_full_labels_and_are_unique() -> None:
    _check_claim_identity(_ledger())


def test_claim_identity_gate_rejects_duplicates_stale_ids_and_wrong_block_kind() -> (
    None
):
    valid = _ledger()
    _check_claim_identity(valid)

    duplicated = json.loads(LEDGER.read_text(encoding="utf-8"))
    duplicated["claims"].append(dict(duplicated["claims"][0]))
    with pytest.raises(AssertionError, match="unique"):
        _check_claim_identity(duplicated)

    stale = json.loads(LEDGER.read_text(encoding="utf-8"))
    for row in stale["claims"]:
        if row["kind"] == "citation" and row["value"].startswith("prop:"):
            row["claim_id"] = "def_" + row["value"].split(":", 1)[1].replace("-", "_")
    with pytest.raises(AssertionError, match="claim_id"):
        _check_claim_identity(stale)

    wrong_source = json.loads(LEDGER.read_text(encoding="utf-8"))
    for row in wrong_source["claims"]:
        if row["kind"] == "citation" and row["value"].startswith("prop:"):
            row["source"] = (
                "docs/manuscript/03b_formalism.md: "
                "definition block declared with this label"
            )
    with pytest.raises(AssertionError, match="block"):
        _check_claim_identity(wrong_source)
