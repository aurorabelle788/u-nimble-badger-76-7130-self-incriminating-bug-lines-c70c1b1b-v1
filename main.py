"""Write one self-incriminating bug-report subject line to /output/entry.txt.

Draft pool considered (printer copies, password lockout, 7pm alarm,
charger plugged into itself, joke resignation sent). The vacation-photo
line won: ordinary stakes, the reporter's blunder is unmistakable, and
the turn lands on the final words.
"""

import os
from pathlib import Path

LINE = (
    "Urgent: app deleted all 2,314 vacation photos after I tapped "
    "'Delete all' to see if it would ask twice"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, len(text)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
