"""Write one pillow alibi line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "You're late because I'm the only one in this bed who knows what time it is, and I've decided not to tell you."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
