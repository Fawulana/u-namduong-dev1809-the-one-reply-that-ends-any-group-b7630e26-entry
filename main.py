"""Write the one reply that ends a heated group chat cold.

Drafts considered, all aiming for a self-enforcing stop rather than
another opinion to argue with:

- "This chat has 47 unread messages and somehow zero new information."
- "Minutes of this meeting: everyone talked, nobody listened, snacks
  were not provided. Meeting adjourned."
- "Careful, I am one screenshot away from letting Mom settle this."
- A mock-official ruling where typing next is itself the loss, so
  silence becomes the only winning move. That one won: it works on
  any topic, in any chat, and the punishment (reading the whole
  thread aloud, calmly, including your own messages) is the joke.
"""

import os
from pathlib import Path

# Polished with a deadpan closer: "No appeals." leaves nothing to reply to.
MESSAGE = (
    "Final ruling: whoever types next loses and must read this whole "
    "thread aloud \u2014 calmly, including their own messages. No appeals."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
