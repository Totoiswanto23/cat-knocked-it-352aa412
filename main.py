"""Write the cat's excuse for knocking it over.

The bounty allows at most 280 characters on a single line, in the cat's
own voice. The program checks that limit before writing ``entry.txt``
into the directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os
from pathlib import Path

MAX_CHARS = 280

ENTRY = (
    "I didn't knock it over — I evicted it from my sunbeam for sitting "
    "there like it paid rent. Neither of us does, but I'm cuter."
)


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it fits the bounty gate.

    The gate is 1-280 characters on a single line. Anything else is a
    programming error in this file, so fail loudly instead of writing
    an entry the checker would reject. The checks are deliberately
    stricter than the gate itself: tabs, control characters, doubled
    spaces, and a missing sentence-ending punctuation mark would all
    read as sloppy output even if a lenient checker let them through.
    """
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\t" in entry:
        raise ValueError("entry must use plain spaces, not tabs")
    if "  " in entry:
        raise ValueError("entry must not contain doubled spaces")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must not contain control characters")
    if not entry[-1] in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    return entry


def output_dir() -> Path:
    """Directory for ``entry.txt``, created if it does not exist yet."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def write_entry(entry: str, out_dir: Path) -> Path:
    """Write ``entry`` to ``entry.txt`` atomically.

    Writing to a sibling temp file and renaming means a checker that
    reads the output mid-write can never observe a truncated entry.
    """
    target = out_dir / "entry.txt"
    tmp = out_dir / "entry.txt.tmp"
    tmp.write_text(entry + "\n", encoding="utf-8")
    tmp.replace(target)
    return target


def main() -> None:
    write_entry(validate(ENTRY), output_dir())


if __name__ == "__main__":
    main()
