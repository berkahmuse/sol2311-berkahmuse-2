#!/usr/bin/env python3
"""SOL Tomorrow entry: short-covering squeeze call.

Writes one sentence to /output/entry.txt (OUTPUT_DIR redirects
locally). Standard library only; byte-identical on every run.
Spot context at build time: SOL near $62.52, up about 6% on the
day, with the session high at $63.27. The call bets that shorts
defending that high become forced buyers tomorrow.
"""

import os
from pathlib import Path

ENTRY = (
    "SOL closes tomorrow, Dec 10, at $64.80: perp shorts who faded "
    "today's 6% squeeze cover above the $63.27 high, and their "
    "buybacks lift spot through it."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must fit the 160 character gate")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
