"""On Hold

Drafts considered
    The same-cup loophole claimed a refill still counts as one cup.
    The spoon-on-unmute version threatened to clink through a meeting.
    The winner turns coffee rings on the desk into unanswered phone rings.

Revision note
    After the first run, I cut the cream joke so "hold" could do double duty.
"""

import os
from pathlib import Path


ENTRY = "3 PM. It's your empty mug. Refill, please? How many rings on your desk till you pick up?"
LIMIT = 160


def main() -> None:
    count = len(ENTRY)
    assert count <= LIMIT, f"Entry exceeds the limit by {count - LIMIT} characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"{count}/{LIMIT} characters. Please hold. By the handle.")


if __name__ == "__main__":
    main()
