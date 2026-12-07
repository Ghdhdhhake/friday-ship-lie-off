#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry.

The contest asks for a single line of 140 characters or fewer: the
most convincing lie a developer tells themselves right before shipping
on a Friday, the one that gets the button pushed. No code, no data,
just the line as it would arrive in a release-day chat.

The lie is specific rather than a generic "tests pass, ship it":
staging worked, so it must be safe — because staging is basically
production, except for the data, the traffic, and the users. The
three exceptions are the whole joke, and the whole self-deception.
One line, 105 characters, no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: staging worked, so Friday is safe — staging is basically prod.
# 105 characters, well under the 140 cap: the lie is the claim that
# staging mirrors prod, and the punchline is the list of everything
# it does not mirror.
ENTRY = "The staging deploy worked, and staging is basically prod except for the data, the traffic, and the users."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 140
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the file holds exactly the entry, byte for
    # byte, so a partial write can never slip through silently.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
