#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins entry.

Writes one short line, in the voice of a phone battery down to
its last 3% charge, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

The joke: the battery is not dying from honest work. Its owner
spent the day watching a video called "How to Stop Wasting
Time" -- twice, at normal speed. One specific, recognisable
detail carries the whole verdict: the self-improvement was
itself the waste, and the battery, the deadpan witness to the
whole day, is the one paying for it. No plain 1% complaint, no
charging-overnight cliche, no stacked grievances.

Gate: UTF-8 text of 1 to 200 characters, not only whitespace,
and the brief asks for 25 words or fewer. This line is 95
characters and 18 words, one sentence, no trailing newline. Pure standard
library, deterministic, no network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm at 3% because you watched a video called "
    "'How to Stop Wasting Time' twice, at normal speed."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)

    # Read back byte for byte: what the gate sees is what we wrote.
    assert target.read_bytes() == data
    # The battery has said its piece; nothing else to spend charge on.
    print(ENTRY)


if __name__ == "__main__":
    main()
