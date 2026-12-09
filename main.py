"""Write the fixed competition entry using only the standard library."""

import os
from pathlib import Path
import sys


RULE = "When strings look identical but compare unequal, dump both as Unicode code points before changing comparison logic."


def main() -> int:
    if not 1 <= len(RULE) <= 200 or not RULE.strip():
        print("Invalid entry: expected 1–200 nonblank characters.", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_file = output_dir / "entry.txt"
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        output_file.write_text(RULE, encoding="utf-8")
    except OSError as exc:
        print(f"Cannot write entry to {output_file}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
