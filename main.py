"""The out-of-office auto-reply a cat sets while its owner is on vacation.

The cat has promoted itself, moved breakfast earlier, and accepts urgent
matters only when they arrive under the door with treats.
"""

from pathlib import Path

TEXT = (
    "Out of office until Monday: I have promoted myself to head of naps, "
    "breakfast moves from 6:40 to 6:12 a.m., and urgent matters may be "
    "slid under the door with treats."
)
LIMIT = 200
SPOT = Path("/output/entry.txt")


def check_text(text):
    """One line, inside the 200-character gate, unmistakably feline."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"text runs {len(text)} chars, gate is 1 to {LIMIT}")
    for needed in ("head of naps", "6:12 a.m.", "under the door"):
        if needed not in text:
            raise ValueError(f"text is missing {needed!r}")
    if "\n" in text or text.strip() != text:
        raise ValueError("text must fit on one clean line")


def send():
    check_text(TEXT)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(TEXT, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != TEXT:
        raise OSError("text on disk differs from the source")
    print(f"cat auto-reply filed: {len(TEXT)} chars, {len(TEXT.split())} words")


if __name__ == "__main__":
    send()
