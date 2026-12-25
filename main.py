"""One-Line Recipe for the Perfect Bowl of Ramen entry.

The gate wants /output/entry.txt as UTF-8 text of 1 to 200
characters, one sentence, no title and no explanation. The line
is a complete cookable recipe in a single breath: a pork-bone
broth simmered 3 hours with ginger and garlic, soy-mirin tare
for seasoning, noodles boiled 90 seconds, chashu, ajitama egg
and scallions on top, and the memorable trick at the end --
black-garlic oil and yuzu zest to wake the fat.
"""

import os

LINE = (
    "Simmer pork bones, ginger and garlic 3 hours, season with "
    "soy-mirin tare, add noodles boiled 90 seconds, top with "
    "chashu, ajitama egg, scallions, and wake the fat with "
    "black-garlic oil and yuzu zest."
)
DESTINATION = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"line is {len(LINE)} characters, outside 1-200")
    if "\n" in LINE:
        raise SystemExit("line must be a single line")
    if not LINE.strip():
        raise SystemExit("line must not be only white space")
    if LINE != LINE.strip():
        raise SystemExit("line must not carry leading or trailing space")
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {DESTINATION} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
