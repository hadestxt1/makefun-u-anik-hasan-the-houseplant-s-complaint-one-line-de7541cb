"""The Houseplant's Complaint, One Line.

Writes one deadpan text message from a houseplant that has gone a week
without water to /output/entry.txt, exactly as the competition asks.
"""

from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

# The plant's message: seven dry days in, two dropped leaves were only
# warning shots, and the next one has the owner's pillow in its sights.
MESSAGE = (
    "Seven days dry: I dropped two leaves as warning shots; "
    "the next one lands on your pillow."
)


def check_message(text: str) -> None:
    """Fail loudly rather than write anything the gate would refuse."""
    if "\n" in text or "\r" in text:
        raise ValueError("message must be a single line")
    if not text.strip():
        raise ValueError("message must not be only whitespace")
    if len(text) > 140:
        raise ValueError("message is over the 140-character gate")
    if len(text.split()) > 20:
        raise ValueError("message is over the 20-word limit")


def main() -> None:
    check_message(MESSAGE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
