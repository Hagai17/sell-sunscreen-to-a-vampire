"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line (163 characters) to /output/entry.txt. The line sells
SPF 100 sunscreen to a vampire dad who has missed every one of his kid's
noon soccer games since 1897: one dab, and he is in the front row instead
of a puff of smoke in the parking lot.

Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters, not
only white space. This program writes exactly the line below, with no
trailing newline, so the file holds exactly 163 characters.
"""

import os

ENTRY = (
    "Your kid's soccer game is at noon and you've missed every one since "
    "1897. SPF 100, one dab, and you're the dad in the front row \u2014 not "
    "the smoke in the parking lot."
)


OUTPUT_PATH = "/output/entry.txt"


def validate_entry(line: str) -> None:
    """Enforce the competition gate: 1 to 199 characters, one line."""
    assert 1 <= len(line) <= 199, f"entry is {len(line)} characters"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not have surrounding white space"
    assert "\n" not in line, "entry must be a single line"


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
