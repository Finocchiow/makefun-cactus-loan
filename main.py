#!/usr/bin/env python3
"""The Cactus Offered a Loan.

One short line: the text message a houseplant sends after a week
without water. The comedy is the depth of the drought measured
socially, not botanically — a week dry is bad enough that even
the cactus, the one neighbour built for exactly this and famously
not fond of anyone, has started offering credit. The plant's
voice is brittle dignity reporting a humiliation, which is how
the neglect lands without a lecture about watering schedules.

The judge reads the line from the output file, so the program
writes it to entry.txt under MAKEFUN_OUTPUT_DIR when set, else
/output when that directory exists, else ./output, and also
prints it. It reads no input, so it completes on empty stdin.
"""

import os

LINE = (
    "It's been a week without water. The cactus just offered me "
    "a loan, and it doesn't even like me."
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
