"""One-line entry: an unpopular food opinion for the dinner table.

Writes exactly one sentence (no trailing newline) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
Pure standard library only; deterministic; no clock, no network, no
reads of any other file.
"""

import os

LINE = "Nobody's grandmother's recipe is actually the best version; it's just the only one nobody is allowed to criticize."


def main():
    if not 1 <= len(LINE) <= 180:
        raise ValueError("LINE must be 1-180 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
