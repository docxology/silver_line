from __future__ import annotations

import json
from pathlib import Path
import re

from .registry import SILVER_KEEPSAKES
from .serialization import registry_digest

BLOCK = re.compile(r"^::: \{\.(?P<kind>[a-z]+)(?P<attrs>[^}]*)\}\s*$", re.M)
LABEL = re.compile(r"#([a-z]+:[a-z0-9-]+)")


def generate(root: Path, *, check: bool = False) -> int:
    formalism = root / "docs/manuscript/03b_formalism.md"
    labels: dict[str, str] = {}
    for match in BLOCK.finditer(formalism.read_text(encoding="utf-8")):
        label = LABEL.search(match.group("attrs"))
        if label:
            name = label.group(1)
            if name in labels:
                raise ValueError(f"duplicate formalism label: {name}")
            labels[name] = match.group("kind")
    if not labels:
        raise ValueError("no formalism labels; ledger generation fails closed")
    claims = []
    for label in sorted(labels):
        prefix, name = label.split(":", 1)
        block_kind = labels[label]
        claims.append(
            {
                "claim_id": f"{prefix}_{name.replace('-', '_')}",
                "kind": "citation",
                "value": label,
                "source": f"docs/manuscript/03b_formalism.md: {block_kind} block declared with this label",
                "source_path": "docs/manuscript/03b_formalism.md",
                "source_tier": "manuscript_formalism_block",
                "freshness": "active",
            }
        )
    claims.append(
        {
            "claim_id": "const_registry_digest",
            "kind": "constant",
            "value": registry_digest(SILVER_KEEPSAKES),
            "source": "derived at generation time from silver_line.registry.SILVER_KEEPSAKES",
            "source_path": "src/silver_line/registry.py",
            "source_tier": "package_constant",
            "freshness": "generated",
        }
    )
    payload = {
        "schema_version": "1.0",
        "purpose": "Declares formalism-block labels and package constants for cross-reference resolution.",
        "boundary": "A row records a declared label or constant, not evidence that a proposition is true.",
        "claims": claims,
    }
    path = root / "data/formalism_claim_ledger.json"
    text = json.dumps(payload, indent=1) + "\n"
    if check:
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            raise ValueError(f"formalism ledger drift: {path.relative_to(root)}")
        print(f"checked {path.relative_to(root)} with {len(claims)} claims")
        return 0
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path.relative_to(root)} with {len(claims)} claims")
    return 0
