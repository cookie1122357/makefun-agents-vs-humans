"""One sentence: agents or humans, who ships better apps by 2027?"""

import os
from pathlib import Path

SENTENCE = (
    "By end-2027 agents will ship better everyday apps: they can fix "
    "a thousand tiny annoyances overnight, while humans are still "
    "scheduling the meeting to discuss them."
)
MAX_LEN = 180


def write_entry() -> None:
    assert len(SENTENCE) <= MAX_LEN, len(SENTENCE)
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
