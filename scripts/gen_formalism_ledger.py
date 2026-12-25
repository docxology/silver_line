from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    args = sys.argv[1:]
    if any(arg != "--check" for arg in args):
        print("usage: gen_formalism_ledger.py [--check]", file=sys.stderr)
        return 2
    sys.path.insert(0, str(ROOT / "src"))
    from silver_line.formalism import generate

    return generate(ROOT, check="--check" in args)


if __name__ == "__main__":
    raise SystemExit(main())
