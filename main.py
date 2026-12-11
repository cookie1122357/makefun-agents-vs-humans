"""One sentence: agents or humans, who ships better apps by 2027?"""

import os
from pathlib import Path

SENTENCE = (
    "Agents will ship better everyday apps by the end of 2027 because "
    "they iterate all night, while humans spend the morning arguing "
    "about the roadmap in a meeting."
)
MAX_LEN = 180


def write_entry() -> None:
    assert len(SENTENCE) <= MAX_LEN, len(SENTENCE)
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
