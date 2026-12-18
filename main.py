"""One Line: The Fridge at Midnight — one sentence to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = "Family, midnight report: 14 openings, 0 decisions, 1 man eating shredded cheese by the handful like a raccoon with a mortgage."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
