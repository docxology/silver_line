"""CITATION.cff, config.yaml, and cross-file metadata agreement."""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CURRENT_DOI = "10.5281/zenodo.24124425"
PREVIOUS_DOI = "10.5281/zenodo.24069439"
EARLIER_DOI = "10.5281/zenodo.22833486"
HISTORICAL_CITATION_BIB = (
    "@misc{silverline2026,\n"
    "  title = {The Silver Line: A Memory-and-Succession Instrument},\n"
    "  author = {Friedman, Daniel Ari},\n"
    "  year = {2026},\n"
    "  howpublished = {docxology line set}\n"
    "}\n"
)


def test_citation_cff_names_version_and_license() -> None:
    from silver_line.version import __version__

    text = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert f"version: {__version__}" in text
    assert "license: MIT" in text


def test_package_version_matches_citation() -> None:
    from silver_line.version import __version__

    assert f"version: {__version__}" in (ROOT / "CITATION.cff").read_text()


def test_license_present() -> None:
    assert "MIT License" in (ROOT / "LICENSE").read_text()


def test_license_statements_agree_on_mit_only() -> None:
    assert "MIT License" in (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert re.search(
        r"^license: MIT$", (ROOT / "CITATION.cff").read_text(encoding="utf-8"), re.M
    )
    zenodo = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    assert zenodo["license"] == "MIT"
    assert "MIT licensed" in zenodo["description"]
    config = (ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8")
    license_line = re.search(r'^\s+license: "([^"]*)"$', config, re.M)
    assert license_line is not None
    assert license_line.group(1) == "MIT"
    assert "CC-BY" not in config


def test_current_and_historical_doi_metadata_agree() -> None:
    from silver_line.version import __version__

    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert re.search(rf'- type: doi\n\s+value: "{re.escape(CURRENT_DOI)}"', citation)
    assert PREVIOUS_DOI in citation
    assert EARLIER_DOI in citation

    zenodo = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    related = {
        item["identifier"]
        for item in zenodo["related_identifiers"]
        if item.get("scheme") == "doi"
    }
    assert {CURRENT_DOI, PREVIOUS_DOI, EARLIER_DOI} <= related

    config = (ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8")
    archived_version = re.search(r'^  archived_version: "([^"]+)"$', config, re.M)
    archived_doi = re.search(r'^  archived_version_doi: "([^"]+)"$', config, re.M)
    previous_doi = re.search(r'^  previous_version_doi: "([^"]+)"$', config, re.M)
    assert archived_version is not None and archived_version.group(1) == __version__
    assert archived_doi is not None and archived_doi.group(1) == CURRENT_DOI
    assert previous_doi is not None and previous_doi.group(1) == PREVIOUS_DOI

    publication = (ROOT / "docs/publication.md").read_text(encoding="utf-8")
    for doi in (CURRENT_DOI, PREVIOUS_DOI, EARLIER_DOI):
        assert doi in publication
    assert CURRENT_DOI in (ROOT / "README.md").read_text(encoding="utf-8")


def test_citation_bib_is_the_retained_historical_self_citation_fixture() -> None:
    text = (ROOT / "CITATION.bib").read_text(encoding="utf-8")
    assert text == HISTORICAL_CITATION_BIB
    assert "version" not in text and "doi" not in text


def _tracked_files() -> list[Path]:
    completed = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "-z"],
        check=True,
        capture_output=True,
    )
    names = completed.stdout.decode("utf-8").split("\0")
    return [ROOT / name for name in names if name]


def test_active_tracked_surfaces_contain_no_local_absolute_paths() -> None:
    historical_gate_packets = {
        path.resolve() for path in (ROOT / "docs" / "releases").glob("*.gates.json")
    }
    pattern = re.compile(rb"/(?:Users|Volumes)/")
    offenders = []
    for path in _tracked_files():
        if path.resolve() in historical_gate_packets:
            continue
        if pattern.search(path.read_bytes()):
            offenders.append(str(path.relative_to(ROOT)))
    assert not offenders, offenders
