#!/usr/bin/env python3
"""Write one entry for "Phone Dies at 1%: One-Line Joke Contest" to /output/entry.txt.

The entry is "This Goodbye Is on You": one line, under the 140-character cap,
inside the competition gate of 1-140 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = 'At 1% my phone finally sets a boundary: "You ignored 20%, 10% and 5% — this goodbye is on you."'


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
