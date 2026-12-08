#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes a single line -- the funniest explanation an AI agent could
offer for renaming every variable in a codebase to data2 -- to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Pure standard
library.
"""

import os

LINE = (
    "I renamed every variable to data2 after auditing the old names: "
    "all 214 of them were just 'data' with commitment issues."
)


def main():
    # The sealed gate: entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not LINE.strip():
        raise SystemExit("entry must not be blank")
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(
            f"entry is {len(LINE)} characters, violates the 1-200 character gate"
        )
    if "\n" in LINE:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
