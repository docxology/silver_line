"""Version authority and derived-artifact freshness."""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_registry_version_in_envelopes_matches() -> None:
    from silver_line.version import REGISTRY_REVISION

    for name in ("silver_line_worked.json", "silver_line_same_subject.json"):
        envelope = json.loads(
            (ROOT / "data" / "envelopes" / name).read_text(encoding="utf-8")
        )
        assert envelope["registry_version"] == REGISTRY_REVISION


def test_all_active_publication_versions_agree() -> None:
    from silver_line.version import __version__

    assert json.loads((ROOT / ".zenodo.json").read_text())["version"] == __version__
    config = (ROOT / "docs/manuscript/config.yaml").read_text()
    assert re.search(r'^  version: "([^"]+)"$', config, re.M).group(1) == __version__


def test_pyproject_version_matches_package() -> None:
    from silver_line.version import __version__

    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert project["project"]["version"] == __version__


def test_readme_version_banner_matches_package() -> None:
    from silver_line.version import __version__

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    match = re.search(
        r"\*\*Silver Line v(?P<version>[0-9]+\.[0-9]+\.[0-9]+)\*\*", readme
    )
    assert match is not None
    assert match.group("version") == __version__


def test_citation_cff_version_matches_package() -> None:
    from silver_line.version import __version__

    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    match = re.search(r"^version: ([^\s]+)$", citation, re.M)
    assert match is not None
    assert match.group(1) == __version__
