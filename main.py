#!/usr/bin/env python3
"""Typing Dots, Then Nothing: The One-Liner Contest

Typed for 40 seconds, deleted it; now dressed for a maybe-wedding.
"""
import os

TEXT = "They typed for 40 seconds, deleted it, and now I'm dressed for a wedding I may not be invited to."
assert len(TEXT) + 1 <= 140


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-26 afternoon: re-ran locally, output verified.
