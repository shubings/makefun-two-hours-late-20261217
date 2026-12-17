"""Two Hours Late, One Perfect Excuse entry, written deterministically.

Writes the entry to entry.txt inside $MAKEFUN_OUTPUT_DIR when set,
otherwise /output/entry.txt, falling back to ./entry.txt.
Stdlib only, no randomness, no network.
"""

import os
from pathlib import Path

# A panicked text to the boss after oversleeping by two hours:
# the hand-soap detail sells the flustered rush better than any
# stock alarm excuse, and it stays within the 25-word limit.
ENTRY = (
    "Boss, sorry: woke up two hours late, brushed my teeth with "
    "hand soap, sprinting in wearing yesterday's shirt. ETA 20 "
    "minutes, please don't fire me."
)

MAX_CHARS = 180


def candidate_paths():
    """Yield output locations in order of preference."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield Path(configured) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    payload = ENTRY + "\n"
    assert len(payload) <= MAX_CHARS
    last_error = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


if __name__ == "__main__":
    main()
