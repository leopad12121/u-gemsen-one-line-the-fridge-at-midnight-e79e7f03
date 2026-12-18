"""The fridge at midnight, reporting to the family chat.

Eight candidates were drafted; the winner merges a system-voice
count (14 openings, 0 decisions) with one concrete detail and an
end-loaded twist. The fixed sentence (126 chars, cap 280) is
written to entry.txt exactly as judged.
"""

import os
from pathlib import Path

ENTRY = (
    "Family, midnight report: 14 openings, 0 decisions, 1 man eating "
    "shredded cheese by the handful like a raccoon with a mortgage."
)


def emit() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(ENTRY, encoding="utf-8")
    if destination.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("entry.txt round-trip mismatch")
    print(f"midnight report verified ({len(ENTRY)} chars) -> {destination}")
    return destination


if __name__ == "__main__":
    emit()
