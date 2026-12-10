"""make.fun entry: one funny line about a phone dying at 1%."""
from __future__ import annotations

import os
from pathlib import Path

# The turn: the "emergency" you were saving the last percent for is the phone dying itself.
LINE = "My phone died at 1%. I'd been saving that 1% for an emergency. This was the emergency."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
