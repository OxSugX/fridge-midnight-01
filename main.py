#!/usr/bin/env python3
"""Write the funniest one-sentence fridge-at-midnight line to entry.txt.

Deterministic, stdlib-only, no network, no secrets, no model calls.
The gate: /output/entry.txt is UTF-8 text of 1 to 280 characters.
The task: one sentence, the funniest line about opening the fridge
at midnight.
"""

import os

ENTRY = (
    "I open the fridge at midnight, re-interview the leftovers I "
    "rejected at dinner, and discover the only thing that has "
    "changed since 11:58 is my standards."
)


def main() -> None:
    # Gate checks, each with a message so a failure says which rule broke.
    # "\r" is rejected too: a carriage return would break the one-line
    # rule on some readers even without a "\n". Leading/trailing space
    # is rejected so no character of the 280 budget is wasted on padding.
    assert ENTRY.strip(), "entry must not be blank"
    assert ENTRY == ENTRY.strip(), "entry must not start/end with space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    assert ENTRY.endswith((".", "!", "?")), "entry must end as a complete sentence"
    # Empty env var counts as unset; a missing output dir is created
    # (and made readable at once), but /output itself is never chmodded.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        if out_dir != "/output":
            os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"entry.txt written: {len(ENTRY)} characters, one line")


if __name__ == "__main__":
    main()
