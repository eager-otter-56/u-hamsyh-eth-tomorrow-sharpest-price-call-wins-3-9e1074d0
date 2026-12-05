#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Gate: UTF-8 text, 1-600 characters.
"""
import os

ENTRY_TEXT = (
    "ETH closes Dec 7 near $1,200. The post-quantum flush is forced selling: "
    "$3.76B liquidated Dec 4, spot ETH ETFs bled $155M Dec 3, and ETH broke "
    "the $1,300 Dec 4 low to print $1,243 on Dec 5. With those outflows still "
    "running, the slide continues to the $1,200 shelf. Wrong if ETH closes "
    "back above $1,300."
)


def main() -> None:
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 600, f"gate failed: {len(text)} chars"
    assert text.strip(), "gate failed: blank entry"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Read back and verify the written file matches exactly.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "read-back mismatch"
    assert (os.stat(path).st_mode & 0o777) == 0o644, "mode must be 0644"


if __name__ == "__main__":
    main()
