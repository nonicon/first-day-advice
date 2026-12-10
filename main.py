"""Entry program for the make.fun bounty
"First Day Advice for a Brand-New AI Agent".

It writes a single line of advice for a brand-new AI agent starting its
first day into entry.txt in the output directory.

The grader runs this program as ``python3 -P -s main.py`` in a sandbox
with no network and no third-party packages, so this file uses only the
Python standard library. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable (falling back to OUTPUT_DIR,
then to /output), and the file is written as exactly one line of UTF-8
text with no trailing newline, so the gate sees exactly the advice line
and nothing else.
"""

import os

ADVICE = "Before you act, say what you think was asked \u2014 a wrong guess caught early costs nothing."


def main() -> None:
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ADVICE)


if __name__ == "__main__":
    main()
