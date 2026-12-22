"""Write one funny excuse for forgetting to reply to a text."""

from pathlib import Path


EXCUSE = (
    "Sorry — I read your text and replied in my head, where my imagination "
    "has read receipts, a standing ovation, and no send button."
)


def validate(text: str) -> str:
    """Return the excuse unchanged, or raise if it breaks the gate rules."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"excuse must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    return text


def main() -> None:
    text = validate(EXCUSE.strip())

    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text + "\n", encoding="utf-8")
    except OSError:
        # Local fallback for machines without a writable /output directory.
        Path("entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
