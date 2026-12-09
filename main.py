"""Writes one instant-noodle upgrade sentence to entry.txt."""

import os
from pathlib import Path

MAX_CHARS = 180
ENTRY_TEXT = "Stir a heaped spoonful of creamy peanut butter into the hot broth until it melts into a rich, nutty dan-dan sauce that clings silkily to every springy noodle."

assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, "ENTRY_TEXT must be between 1 and 180 characters."
assert ENTRY_TEXT.strip(), "ENTRY_TEXT cannot be blank."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    entry_file = out_path / "entry.txt"
    entry_file.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(entry_file, 0o644)

    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
