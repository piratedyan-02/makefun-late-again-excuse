#!/usr/bin/env python3
"""Write one line of text to /output/entry.txt.

Entry for the make.fun bounty "Late Again: Funniest One-Line Excuse"
($2, https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It reads like a real excuse someone would give a boss, stacks three escalating obstacles, and lands on a premise the rest of the field won't be using: the goose.
"""

import os
from pathlib import Path

LINE = (
    'My GPS rerouted me through a traffic jam, a parade, and a goose — and honestly, the goose had the right of way.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
