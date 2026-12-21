#!/usr/bin/env python3
"""Write the one-line entry for the hitting-snooze excuse bounty.

The judge weighs humor first, then originality, then clarity, and
sees only the words. The excuse treats the dream as a second job
with stakes: wake up now and the raise negotiation collapses, so
five more minutes is career protection, not laziness.
"""

import os
from pathlib import Path

LINE = (
    "Please, five more minutes — I was mid-dream negotiating a raise "
    "with my boss, and waking up now would leave me unemployed in "
    "both worlds."
)


# Construction note: "both worlds" lands last because it widens one
# snooze into losing two jobs at once, which is the joke's payoff.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
