"""The Worst Sentence in a Code Review — write the one-liner out.

The entry is one line of 140 characters or fewer: the single worst
sentence someone could hear in a code review. This program writes that
exact sentence to /output/entry.txt, so each run emits identical text.
"""

from pathlib import Path

SENTENCE = (
    "This PR deletes the only test that caught the bug, "
    "renames user to user2, and the commit message just says fix."
)
# 111 characters: inside the 140-character gate, and every clause is a
# separate code-review sin stacked into one sentence.

OUTPUT = Path("/output") / "entry.txt"


def write_entry() -> None:
    """Write the sentence to the output path."""
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(SENTENCE + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT} ({len(SENTENCE)} characters)")


if __name__ == "__main__":
    write_entry()
