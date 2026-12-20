"""One line from a houseplant that has given up.

Writes the entry line to /output/entry.txt as a single UTF-8 line.
The plant is done: every morning its owner pokes the soil, agrees
it is dry, and then makes coffee instead. It stopped waiting.
"""

import os

LINE = (
    "Don't bother now. Every morning you poke my soil, agree I'm dry, "
    "then make yourself coffee. I stopped waiting."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160
# The line above is 110 characters: resignation first ("Don't bother
# now"), the daily soil-poke ritual in the middle, and surrender last
# ("I stopped waiting"). No explanation is written to the output file;
# the file holds the line and nothing else.


def validate(line):
    """Check the line fits the one-line, 1-160 character format."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line with no line breaks")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing space")
    return line


def main():
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
