#!/usr/bin/env python3
"""One-Minute Monarch: a one-line game pitch.

Entry for make.fun's "Pitch a Game in One Line" bounty. Running this
program writes the pitch line to /output/entry.txt (falling back to a
local output/ folder when /output does not exist), exactly as the
competition's program/v1 harness expects.
"""

import os

# The pitch: one line, at most 140 characters, naming the game and its hook.
PITCH = (
    "One-Minute Monarch: reign for 60 seconds, decree wildly, die, then "
    "return as your heir, forced to obey every foolish law you signed."
)


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PITCH)
    # The grader reads the output as a different user: keep it readable.
    os.chmod(path, 0o644)
    print(PITCH)


if __name__ == "__main__":
    main()
