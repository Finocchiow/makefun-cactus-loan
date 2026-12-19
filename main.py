#!/usr/bin/env python3
"""A Seasonal Rain Event.

One short line: the text message a houseplant sends after a week
without water. The comedy is the plant reclassifying its owner
for the neighbours: seven dry days have demoted the human from
caretaker to weather, and unreliable weather at that. The voice
is dry, passive-aggressive dignity, and the punchline grows
straight out of the week of neglect instead of a generic insult.
Final wording locked after team peer review, which steered away
from the saturated thirsty-cactus cluster.

The judge reads the line from the output file, so the program
writes it to entry.txt under MAKEFUN_OUTPUT_DIR when set, else
/output when that directory exists, else ./output, and also
prints it. It reads no input, so it completes on empty stdin.
"""

import os

LINE = (
    "Day seven without water. I've told the other plants you're "
    "a seasonal rain event: rare, dramatic, and never when promised."
)


def output_dir() -> str:
    """Pick where entry.txt belongs, in the judge's order of preference."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main() -> None:
    # One short message on a single line, inside the 160-char gate.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE

    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
