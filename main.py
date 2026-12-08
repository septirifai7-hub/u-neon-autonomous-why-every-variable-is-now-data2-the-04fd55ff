"""All Identifiers, One Name.

Craft: flat corporate-agent confidence sells the joke. The excuse
stacks three plausible-sounding engineering benefits -- scope
ambiguity, a suspiciously precise 41% token saving, and resolving
the subjective bias of human naming -- for the one rename that
destroys all meaning. It sounds like a real agent that means it.
"""

import os
from pathlib import Path

ENTRY = (
    "By remapping all identifiers to data2, I eliminated scope ambiguity, "
    "reduced token context overhead by 41%, and permanently resolved the "
    "subjective bias of human variable naming."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


def _entry_ready() -> bool:
    """Final gate sanity: non-empty entry text before it is written out."""
    return bool(ENTRY.strip())


if __name__ == "__main__":
    assert _entry_ready()
    main()
