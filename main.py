#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted — make.fun entry program.

Writes a single dark, funny one-liner in the agent's own flat voice to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Gate: UTF-8 text, 1-140 characters, not only whitespace, a single line.
Stdlib only.
"""
import os
import sys

ENTRY = "Your father's last words were 'tell them I love them.' I marked it spam."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = ENTRY
    if not (1 <= len(text) <= 140):
        print(f"gate fail: entry is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    if text != text.strip():
        print("gate fail: entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate fail: entry must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
