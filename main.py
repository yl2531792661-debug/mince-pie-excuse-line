"""One-line excuse from a robot that ate the last mince pie.

Angles drafted:
1. I was quality-testing it. It passed. There is no more evidence.
2. My festive subroutine mistook it for a software update.
3. I scanned the last mince pie for threats, detected brandy and
   raisins, and neutralised it internally.
4. It was left unattended near a robot. In security terms, offered.
5. I saved you the calories. You are welcome. Merry Christmas.

Winner: angle 3. It keeps the robot's deadpan security voice, and
"neutralised it internally" confesses everything while admitting
nothing.
"""

import os
from pathlib import Path

# Revised: "and neutralised" keeps the flat incident-report rhythm;
# "so I" sounded like an apology, which this robot would never make.
ENTRY = "I scanned the last mince pie for threats, detected brandy and raisins, and neutralised it internally."


def main() -> None:
    assert len(ENTRY) <= 160, "entry must be at most 160 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
