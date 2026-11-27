import os
import unicodedata
from pathlib import Path

WORD = "Ringmaster"
MAX_CHARS = 30
OUTPUT_NAME = "entry.txt"


def validate_word(word):
    if not isinstance(word, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(word) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 30 characters")
    if len(word.split()) != 1 or word != word.strip():
        raise ValueError("entry must be a single word")
    if not word.isprintable():
        raise ValueError("entry must contain only printable characters")
    if any(unicodedata.category(char).startswith("C") for char in word):
        raise ValueError("entry must have no control characters")
    return word.encode("utf-8")


def destination():
    custom = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    folder = Path(custom) if custom else Path("/output")
    return folder / OUTPUT_NAME


def main():
    data = validate_word(WORD)
    path = destination()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


if __name__ == "__main__":
    main()
