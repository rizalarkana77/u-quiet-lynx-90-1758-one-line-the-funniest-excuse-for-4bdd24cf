#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Print one funny, manager-safe excuse for being late to work.

The excuse is kept as a single line so it can be pasted directly
into a chat message or status update.
"""

EXCUSE = (
    "Sorry I'm late — my alarm clock resigned, my cat promoted itself "
    "to manager, and the bus left without my approval."
)

def main() -> None:
    """Validate the one-line constraint, then print the excuse."""
    assert "\n" not in EXCUSE, "excuse must stay on one line"
    assert len(EXCUSE) == 114, f"expected 114 characters, got {len(EXCUSE)}"
    print(EXCUSE)


if __name__ == "__main__":
    main()
