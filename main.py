"""Write the deterministic Wi-Fi backup-plan entry using only the standard library."""

import os
from pathlib import Path


MAX_CHARACTERS = 240
LINE = (
    "When the Wi-Fi dies, I'll interview my abandoned hobbies and ask the guitar "
    "to explain its six-year gap."
)


def validate_line(line: str) -> None:
    """Reject invalid entries before creating or writing the output file."""
    if not line.strip():
        raise ValueError("The entry must not be empty or whitespace-only.")
    if line.splitlines() != [line]:
        raise ValueError("The entry must contain exactly one line without line breaks.")
    if len(line) > MAX_CHARACTERS:
        raise ValueError("The entry must contain at most 240 characters.")
    if line[-1] not in ".!?" or sum(line.count(mark) for mark in ".!?") != 1:
        raise ValueError("The entry must have exactly one sentence-ending mark at the end.")


def main() -> None:
    validate_line(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
