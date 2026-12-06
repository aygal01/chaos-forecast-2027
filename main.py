"""The 2027 Chaos Forecast Open — one-line forecast entry.

Writes a single forecast line (at most 140 characters) to
/output/entry.txt and prints it to stdout.
"""

import os

ENTRY = (
    "March 2027: the ATM outside the shuttered bank spits out $20s "
    "to a cheering queue, and a nurse laughs, 'Rent's paid — who's next?'"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    if not line or len(line) > MAX_CHARS:
        raise ValueError(
            f"entry must be 1-140 characters, got {len(line)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The graded output is the file: confirm it holds exactly this one line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "entry file does not hold exactly one line"
    print(line)


if __name__ == "__main__":
    main()
