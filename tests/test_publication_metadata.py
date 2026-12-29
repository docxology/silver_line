"""CITATION.cff, config.yaml, and cross-file metadata agreement."""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIVED_VERSION = "0.5.0"
ARCHIVED_DOI = "10.5281/zenodo.24124425"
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
    current, references = citation.split("references:", 1)
    assert ARCHIVED_DOI not in current
    assert "date-released:" not in current
    archive = references.split("  - type: software")[1]
    assert f'version: "{ARCHIVED_VERSION}"' in archive
    assert 'date-released: "2026-11-09"' in archive
    assert f'doi: "{ARCHIVED_DOI}"' in archive
    assert PREVIOUS_DOI in citation
    assert EARLIER_DOI in citation

    zenodo = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    related = {
        item["identifier"]
        for item in zenodo["related_identifiers"]
        if item.get("scheme") == "doi"
    }
    assert {ARCHIVED_DOI, PREVIOUS_DOI, EARLIER_DOI} <= related

    config = (ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8")
    archived_version = re.search(r'^  archived_version: "([^"]+)"$', config, re.M)
    archived_doi = re.search(r'^  archived_version_doi: "([^"]+)"$', config, re.M)
    previous_doi = re.search(r'^  previous_version_doi: "([^"]+)"$', config, re.M)
    assert (
        archived_version is not None and archived_version.group(1) == ARCHIVED_VERSION
    )
    assert ARCHIVED_VERSION != __version__
    assert 'release_status: "unreleased"' in config
    assert archived_doi is not None and archived_doi.group(1) == ARCHIVED_DOI
    assert previous_doi is not None and previous_doi.group(1) == PREVIOUS_DOI

    publication = (ROOT / "docs/publication.md").read_text(encoding="utf-8")
    for doi in (ARCHIVED_DOI, PREVIOUS_DOI, EARLIER_DOI):
        assert doi in publication
    assert ARCHIVED_DOI in (ROOT / "README.md").read_text(encoding="utf-8")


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
        if path.resolve() in historical_gate_packets or not path.is_file():
            continue
        if pattern.search(path.read_bytes()):
            offenders.append(str(path.relative_to(ROOT)))
    assert not offenders, offenders


def test_codemeta_matches_release_metadata() -> None:
    from silver_line.version import __version__

    meta = json.loads((ROOT / "codemeta.json").read_text(encoding="utf-8"))
    assert meta["name"] == "silver_line"
    assert meta["version"] == __version__
    assert meta["license"] == "https://spdx.org/licenses/MIT"
    assert meta["codeRepository"] == "https://github.com/docxology/silver_line"
    assert meta["description"] == (
        "A memory-and-succession line: what is preserved, what is entrusted to "
        "whom, what is allowed to lapse."
    )
    assert "datePublished" not in meta
    assert "dateCreated" not in meta
    assert meta["dateModified"] == "-".join(__version__.split(".")[:3])
    assert "Apache" not in json.dumps(meta)
    assert "compliance-" not in json.dumps(meta)


def test_pyproject_declares_pep639_mit_license() -> None:
    import tomllib

    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert project["project"]["license"] == "MIT"
    assert project["project"]["license-files"] == ["LICENSE"]
    requires = project["build-system"]["requires"]
    assert any(req.startswith("setuptools>=") for req in requires)
    assert "setuptools>=77" in requires


def test_manuscript_files_are_cited_sections_only() -> None:
    config = (ROOT / "docs" / "manuscript" / "config.yaml").read_text(encoding="utf-8")
    block = config.split("files:", 1)[1]
    files = re.findall(r"^\s+-\s+(\S+)\s*$", block, re.M)
    assert files == [
        "00_abstract.md",
        "01_introduction.md",
        "02_method.md",
        "03b_formalism.md",
        "04_examples.md",
        "05_limits.md",
        "06_conclusion.md",
    ]
    assert "99_references.md" not in files
    assert not (ROOT / "docs" / "manuscript" / "99_references.md").exists()
    for name in files:
        path = ROOT / "docs" / "manuscript" / name
        assert path.is_file() and path.stat().st_size > 0, name
    bib = (ROOT / "docs" / "manuscript" / "references.bib").read_text(encoding="utf-8")
    assert bib.strip()
    assert "https://github.com/docxology/silver_line" in bib
    assert "compliance-" not in bib
    readme = (ROOT / "docs" / "manuscript" / "README.md").read_text(encoding="utf-8")
    assert "references.bib" in readme
    assert "metadata" in readme.lower()
    assert "does not render" in readme.lower() or "not rendered" in readme.lower()


def test_active_tracked_surfaces_contain_no_compliance_names() -> None:
    offenders = []
    for path in _tracked_files():
        if path.resolve().is_dir() or path.name == "test_publication_metadata.py":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for marker in ("compliance-", "Generated-by-hand starting point"):
            if marker in text:
                offenders.append((str(path.relative_to(ROOT)), marker))
    assert not offenders, offenders


def test_generated_api_index_is_current() -> None:
    from silver_line.apidocs import check_api_index, render_api_index

    assert check_api_index(ROOT)
    content = render_api_index(ROOT)
    assert "src." not in content
    assert "# API index — `silver_line`" in content
    for expected in (
        "## `silver_line`",
        "## `silver_line.evaluator`",
        "## `silver_line.figures`",
        "`read_succession`",
        "`restore_source`",
        "`build_artifacts`",
    ):
        assert expected in content
    assert content == (ROOT / "docs" / "api" / "index.md").read_text(encoding="utf-8")


def test_documentation_index_links_every_maintained_doc_once() -> None:
    docs = ROOT / "docs"
    index = docs / "documentation-index.md"
    text = index.read_text(encoding="utf-8")
    linked = [
        target.strip().split("#", 1)[0]
        for target in re.findall(r"\]\(([^)]+)\)", text)
        if target.strip().split("#", 1)[0].endswith(".md")
    ]
    duplicates = sorted({name for name in linked if linked.count(name) > 1})
    assert not duplicates, duplicates
    expected = {
        path.relative_to(docs).as_posix()
        for path in docs.rglob("*.md")
        if ".git" not in path.parts
    }
    assert expected == set(linked), sorted(expected ^ set(linked))
    for target in linked:
        assert (docs / target).is_file(), target
