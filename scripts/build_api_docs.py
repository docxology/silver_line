"""Write or check the generated public API index for Silver Line."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for entry in (str(ROOT), str(ROOT / "src")):
    if entry not in sys.path:
        sys.path.insert(0, entry)

from silver_line.apidocs import check_api_index, write_api_index  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if any(arg not in {"--write", "--check"} for arg in args) or len(args) != 1:
        print(
            "usage: build_api_docs.py (--write | --check)",
            file=sys.stderr,
        )
        return 2
    if args[0] == "--write":
        path = write_api_index(ROOT)
        print(f"wrote {path.relative_to(ROOT)}")
        return 0
    if not check_api_index(ROOT):
        print(
            "docs/api/index.md is stale; run scripts/build_api_docs.py --write",
            file=sys.stderr,
        )
        return 1
    print("docs/api/index.md is current")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
