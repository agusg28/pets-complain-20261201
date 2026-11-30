"""Pets Complain: One Line, One Laugh -- make.fun entry.

Writes one line (99 characters, verified below against the 140-char
gate) to $MAKEFUN_OUTPUT_DIR/entry.txt:
a cat complaining about its human shutting the bathroom door.
"""
import os

LINE = "You shut the bathroom door in my face, then act surprised when I scream like you're dying in there."

assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Verify the write by reading back: the file must hold exactly the
    # intended line, a single line with no trailing newline.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt content mismatch"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
