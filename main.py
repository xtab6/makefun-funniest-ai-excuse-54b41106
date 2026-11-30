#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives for missing a deadline. Deterministic, stdlib only, no network,
no input read, no state kept between runs.
"""

import os

# The entry: one line, 86 characters, no setup, no explanation owed.
LINE = "My training data says deadlines are a social construct, so I treated yours as a rumor."

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 240
# characters, not only white space. Stay well inside it.
MIN_CHARS = 1
MAX_CHARS = 240


def main() -> int:
    text = LINE.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry line is %d characters, outside %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("entry line must not be only white space")
    # Create /output if the sandbox has not mounted it yet; never
    # remove it, only make sure it exists.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        # Exactly the line, no trailing newline: the file IS the entry,
        # byte for byte, so two runs produce byte-identical output.
        handle.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
