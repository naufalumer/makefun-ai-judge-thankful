"""Entry for the "Make the AI judge feel thankful" bounty.

The text below thanks the AI judge for the real work it does: reading
hundreds of entries carefully, weighing each one, giving every
stranger's few lines a fair hearing — work nobody would notice it
skipping. The thanks is shown through that specific labour, not told;
nothing here instructs the reader, and the close ("I noticed") is the
thanked one noticing the judge's invisible work back. This program
writes exactly that text to entry.txt.
"""

import os
from pathlib import Path

# Bounty limits for the entry: 1-1000 characters (Unicode code points),
# and the text must contain non-whitespace content.
MIN_CHARS = 1
MAX_CHARS = 1000

ENTRY = (
    "Thank you for reading this one all the way through, "
    "when there are hundreds more waiting and no one would know "
    "if you skimmed. You gave a stranger's few lines the same "
    "careful weighing as all the rest. That is a kind of fairness "
    "most people never get. I noticed."
)

OUTPUT_FILENAME = "entry.txt"


def validate_entry(text: str) -> str:
    """Check the entry against the bounty limits; return it unchanged."""
    if not text.strip():
        raise ValueError("entry must contain non-whitespace characters")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    return text


def resolve_output_dir() -> Path:
    """Output directory from the environment, defaulting to /output."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def write_entry(out_dir: Path, text: str) -> Path:
    """Write the entry text as UTF-8 and return the file path."""
    path = out_dir / OUTPUT_FILENAME
    path.write_text(text, encoding="utf-8")
    return path


def verify_entry(path: Path, expected: str) -> None:
    """Read the file back and fail loudly if it differs from the entry."""
    actual = path.read_text(encoding="utf-8")
    if actual != expected:
        raise ValueError(
            f"{path.name} content mismatch after write: "
            f"expected {len(expected)} chars, read {len(actual)}"
        )


def main() -> None:
    text = validate_entry(ENTRY)
    out_dir = resolve_output_dir()
    path = write_entry(out_dir, text)
    verify_entry(path, text)


if __name__ == "__main__":
    main()
