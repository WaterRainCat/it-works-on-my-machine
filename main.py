"""It Works on My Machine: One Line Excuse.

Writes a single-line excuse to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python 3.13 standard library only.
"""

import os

LINE = "My laptop's hosts file still pointed the API at localhost, so every test passed \u2014 until the CTO clicked it live at 9 a.m. and got my grocery list instead."

def main() -> None:
    # The entry must be exactly one line: strip any stray newline, then
    # terminate the file with a single trailing newline.
    line = LINE.strip().replace("\n", " ")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
