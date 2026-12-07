"""The 2027 Chaos Forecast Open — entry program.

Writes a single original forecast line (at most 140 characters) about how
chaotic the 2027 economic crisis will be, to /output/entry.txt.
"""

import os

# One original forecast, written for this bounty: a concrete scene (a lone
# loaf on a shelf, a food-bank queue), a number ($9), and the line a person
# hears out loud when the crisis lands ("Declined.").
FORECAST = (
    "By March 2027, a $9 loaf sits alone on the shelf, "
    "the food-bank queue wraps the block, "
    "and the till just says: 'Declined.'"
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the forecast against the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 140
    characters, not only white space, on a single line.
    """
    if not isinstance(text, str):
        raise TypeError("forecast must be a string")
    if not (1 <= len(text) <= 140):
        raise ValueError(
            f"forecast must be 1-140 characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("forecast must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("forecast must be a single line")
    text.encode("utf-8")
    return True


def write_entry(path=OUTPUT_PATH):
    """Write the forecast line to the output file, exactly as given."""
    validate(FORECAST)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(FORECAST)
    return path


if __name__ == "__main__":
    validate(FORECAST)
    write_entry()
    print(FORECAST)
    print(f"({len(FORECAST)} characters)")
