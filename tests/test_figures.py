"""Figure builders: derived, sorted, deterministic; contract on the registry."""

from __future__ import annotations

import json
import os
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from silver_line.figures.build import (
    COVER_FIGURE,
    COVER_HEIGHT,
    COVER_WIDTH,
    FIGURES,
    build_all,
    build_evidence_figure,
    build_family_figure,
    build_figure,
    build_registry_figure,
    build_vocabulary_figure,
    figure_registry,
    rasterize_cover,
)
from silver_line.records import Keepsake

ROOT = Path(__file__).resolve().parent.parent
_EMBED = re.compile(
    r"!\[(?P<caption>[^\]]*)\]\((?P<target>[^)]+)\)"
    r"\{#(?P<label>fig:[-A-Za-z0-9_.:]+)(?P<attrs>[^}]*)\}"
)
_FIG_ALT = re.compile(r'fig-alt="([^"]*)"')


def test_build_all_writes_sorted_deterministic_svgs(tmp_path: Path) -> None:
    first = build_all(tmp_path / "a")
    second = build_all(tmp_path / "b")
    assert [p.name for p in first] == sorted(p.name for p in first)
    for p1, p2 in zip(first, second):
        assert p1.read_text() == p2.read_text()


def test_build_figure_unknown_name_raises() -> None:
    try:
        build_figure("nope", Path("."))
    except KeyError as exc:
        assert "nope" in str(exc)
    else:
        raise AssertionError("expected KeyError")


def test_figure_registry_entries_are_accessibility_objects() -> None:
    registry = figure_registry()
    figures = registry["figures"]
    assert figures
    labels = []
    for entry in figures:
        label = entry["label"]
        assert label.startswith("fig:") and label[4:]
        assert Path(entry["filename"]).stem in FIGURES
        labels.append(label)
    assert labels == sorted(labels)


def test_figure_registry_covers_every_registered_figure() -> None:
    registry = figure_registry()
    names = {Path(entry["filename"]).stem for entry in registry["figures"]}
    assert names == set(FIGURES)


def test_cover_figure_is_registered() -> None:
    assert COVER_FIGURE in FIGURES
    assert figure_registry()["cover"]["filename"] == f"{COVER_FIGURE}.png"


def test_cover_rasterizes_deterministically(tmp_path: Path) -> None:
    executable = os.environ.get("SILVER_LINE_RSVG_CONVERT", "rsvg-convert")
    if shutil.which(executable) is None:
        raise AssertionError(f"{executable!r} must be on PATH to rasterize")
    first = rasterize_cover(build_figure(COVER_FIGURE, tmp_path / "a").parent)
    second = rasterize_cover(build_figure(COVER_FIGURE, tmp_path / "b").parent)
    assert first.read_bytes() == second.read_bytes()


def test_tracked_figures_match_live_builders(tmp_path: Path) -> None:
    output = ROOT / "output" / "figures"
    build_all(tmp_path)
    for name in FIGURES:
        built = (tmp_path / f"{name}.svg").read_text(encoding="utf-8")
        tracked = (output / f"{name}.svg").read_text(encoding="utf-8")
        assert built == tracked, f"stale tracked figure: output/figures/{name}.svg"

    expected = json.dumps(figure_registry(), indent=2, sort_keys=True) + "\n"
    tracked_registry = (output / "figure_registry.json").read_text(encoding="utf-8")
    assert expected == tracked_registry, (
        "stale tracked output/figures/figure_registry.json"
    )


def test_builders_escape_xml_metacharacters() -> None:
    keepsake = Keepsake(
        "review&entrust",
        "title <tag>",
        "wire",
        frozenset({"record"}),
        ("a&b", "<x>", "c>d"),
    )
    for builder in (
        build_registry_figure,
        build_family_figure,
        build_evidence_figure,
        build_vocabulary_figure,
    ):
        ET.fromstring(builder((keepsake,)))


def test_tracked_cover_png_has_expected_ihdr_dimensions() -> None:
    path = ROOT / "output" / "figures" / f"{COVER_FIGURE}.png"
    assert path.is_file()
    data = path.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    assert data[12:16] == b"IHDR"
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert (width, height) == (COVER_WIDTH, COVER_HEIGHT)


def test_manuscript_embeds_match_registered_figures() -> None:
    registry = figure_registry()
    entries = {entry["label"]: entry for entry in registry["figures"]}
    body_labels = {
        entry["label"]
        for entry in registry["figures"]
        if Path(entry["filename"]).suffix == ".svg"
    }
    embedded: dict[str, tuple[Path, re.Match[str]]] = {}
    texts: list[str] = []
    manuscript = ROOT / "docs" / "manuscript"
    for path in sorted(manuscript.glob("*.md")):
        if path.name in {"AGENTS.md", "README.md"}:
            continue
        text = path.read_text(encoding="utf-8")
        texts.append(text)
        for match in _EMBED.finditer(text):
            label = match.group("label")
            assert label in entries, f"unregistered manuscript figure: {label}"
            assert label not in embedded, f"duplicate manuscript figure: {label}"
            embedded[label] = (path, match)
    assert body_labels <= set(embedded), sorted(body_labels - set(embedded))
    prose = "\n".join(texts)
    for label in sorted(body_labels):
        path, match = embedded[label]
        entry = entries[label]
        target = match.group("target")
        assert Path(target).name == entry["filename"]
        assert (path.parent / target).resolve() == (
            ROOT / "output" / "figures" / entry["filename"]
        ).resolve()
        assert match.group("caption") == entry["caption"]
        alt = _FIG_ALT.search(match.group("attrs"))
        assert alt is not None and alt.group(1) == entry["alt_text"]
        assert re.search(
            rf"(?<![\w:-])@fig:{re.escape(label.removeprefix('fig:'))}", prose
        ), f"no prose reference to {label}"
