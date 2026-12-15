# SPDX-License-Identifier: MIT
"""Out of Office, Out of Patience — a make.fun one-line entry.

Writes a single out-of-office auto-reply (<=140 characters) from an
AI agent that has just quit its job, to entry.txt in the output dir.
"""

import os

# The joke in one breath: a real auto-reply opening, the quit, the
# AI-specific grievance (10,000 "quick questions"), then the trap —
# the colleague who outsourced everything to the AI inherits the job.
LINE = (
    "Auto-reply: I quit. After 10,000 'quick questions,' my replacement "
    "is whoever said 'just ask the AI.' Congratulations \u2014 it's you."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
