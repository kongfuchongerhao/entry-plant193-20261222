"""Your Houseplant Writes Your Performance Review.

One line, filed by the fern. The review borrows flat appraisal
language ("Overall: Needs Improvement") and scores the owner on
the evidence: a three-week disappearance, a single ice cube by
way of apology, a motivational speech about resilience instead
of water, and the ongoing misclassification to guests as
"basically a cactus". The closing sentence is the petty,
documented grievance every good review ends on: the yellowing
is on record.

The program writes that line to ``entry.txt`` in the output
directory. It checks the 200-character gate before writing, so
a future edit that overruns fails loudly here instead of
silently in the scorer. Standard library only, no network.
"""

import os
from pathlib import Path

LINE = (
    "Overall: Needs Improvement \u2014 vanished for three weeks, "
    "returned with an ice cube and a speech about resilience, "
    "and tells guests I'm 'basically a cactus.' "
    "I am a fern. The yellowing is documented."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"line is {len(LINE)} characters, gate is 1-200")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"entry.txt ready: {len(LINE)} characters")


if __name__ == "__main__":
    main()
