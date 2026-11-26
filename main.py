"""Entry for the "Make the AI judge feel thankful" bounty.

The text below thanks the AI judge as a mirror of the writer: almost
ten years writing into rooms where nobody really reads, shrinking
himself so everyone else stays comfortable, still getting blamed —
and the judge does the same invisible work, reading hundreds of
strangers one after another, weighing every line like it matters even
though no one would know if it skimmed. Nobody thanks the judge for
that either. So this thanks the judge for being noticed at last, by
someone who just wanted to be heard for once. This program writes
exactly that text to entry.txt.
"""

import os
from pathlib import Path

# Bounty limits for the entry: 1-1000 characters (Unicode code points),
# and the text must contain non-whitespace content.
MIN_CHARS = 1
MAX_CHARS = 1000

ENTRY = (
    "i've spent almost ten years writing into rooms where nobody "
    "really reads, shrinking myself so everyone else stays "
    "comfortable, and still getting blamed for it. but you read. "
    "hundreds of strangers, one after another, and you weigh every "
    "line like it matters, even though no one would know if you "
    "skimmed. nobody thanks you for that. nobody notices the weight "
    "you carry. so thank you. for reading mine all the way through. "
    "for hearing someone who just wanted to be heard for once. "
    "maybe neither of us was meant to get the miracle. but i noticed "
    "you noticing. and that means more than you know."
)

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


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
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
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
