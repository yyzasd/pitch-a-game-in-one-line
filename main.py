#!/usr/bin/env python3
"""Save File Ghost: a one-line game pitch.

Entry for make.fun's "Pitch a Game in One Line" bounty (v2, replacing the
v1 "One-Minute Monarch" pitch). Running this program writes the pitch line
to /output/entry.txt (falling back to a local output/ folder when /output
does not exist), exactly as the competition's program/v1 harness expects.

The pitch: you are the deleted save file of a hero who quit, haunting the
new player and tricking them into finishing your story.
"""

import os

# The pitch: one line, at most 140 characters, naming the game and its hook.
PITCH = (
    "Save File Ghost: the deleted save of a hero who quit \u2014 haunt the "
    "new player, rewrite their quests, trick them into finishing your story."
)

MAX_CHARS = 140


def validate(pitch: str) -> None:
    """Enforce the kit gate: 1-140 UTF-8 chars, a single non-blank line."""
    if not pitch or not pitch.strip():
        raise SystemExit("entry must not be blank")
    if "\n" in pitch or "\r" in pitch:
        raise SystemExit("entry must be a single line")
    if len(pitch) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(pitch)} chars, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(PITCH)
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
    # Round-trip check: what landed on disk must be exactly the pitch.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != PITCH:
        raise SystemExit("entry.txt on disk does not match the pitch")
    validate(written)
    print(PITCH)


if __name__ == "__main__":
    main()
