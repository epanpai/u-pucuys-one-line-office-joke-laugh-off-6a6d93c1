#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — make.fun entry.

Writes the chosen one-line office joke to /output/entry.txt.
Python 3 standard library only.

The entry redefines the corporate buzzword "synergy" as five people
covering the work of the one colleague who quit — a manager-centred,
fresh angle on attrition-era office life, chosen over six other
candidates (mouse-tracking boss, standup-that-became-a-sit-down,
pizza-party HR, thermostat, meeting-about-meetings) for its tight
reversal and its punchline landing on the final words.
"""

import os

ENTRY = "Our manager calls it synergy when five people do the job of the one person who quit."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters (gate)"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "round-trip mismatch"
    assert written.decode("utf-8") == ENTRY, "utf-8 decode round-trip mismatch"
    print(f"Wrote {len(written)} bytes to {path}")


if __name__ == "__main__":
    main()
