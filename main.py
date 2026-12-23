"""Write one 3 PM text from an empty desk mug to /output/entry.txt."""

from pathlib import Path

# A breakup-text voice, but the ring is the coffee ring: specific, a little
# dramatic, and the laugh lands on the last words.
TEXT = (
    "it's me, your mug. no pressure, but you said 'one sec' at 11:40. "
    "it's 3, I'm empty, and I'm still wearing the ring from when you loved me."
)

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 160


def check(text: str) -> str:
    """Return the text unchanged, or fail loudly if it breaks the gate."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, over {MAX_CHARS}")
    return text


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(check(TEXT), encoding="utf-8")


if __name__ == "__main__":
    main()
