"""Your Fridge Light Saw Everything at 3 A.M.

One line spoken by the fridge light, 160 characters or fewer, written to
/output/entry.txt and printed. Make.fun bounty entry.

The brief's four beats, asserted before anything is written:
  1. names the leftover concretely
  2. gives the excuse made at the open door
  3. names who gets blamed at breakfast
  4. turns on its last clause
"""

import os

# Spoken by the fridge light: door open, hand in the cake, 3 a.m.
LINE = (
    "Your sister's birthday cake, last slice, 'just checking it's fresh' at 3 a.m. "
    "\u2014 the dog takes the blame at breakfast, but I don't sleep, and I saw your hand."
)

MAX_LEN = 160
OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")

# (beat, substring the line must contain). Checked against the lowercased line.
BEATS = (
    ("names the leftover", "birthday cake, last slice"),
    ("gives the excuse", "'just checking it's fresh'"),
    ("names who gets blamed", "dog takes the blame at breakfast"),
    ("speaker is the light", "i don't sleep"),
    ("turn lands in the last clause", "and i saw your hand"),
)


def check_line() -> None:
    assert LINE.strip(), "the line is blank"
    assert len(LINE) <= MAX_LEN, f"the line is {len(LINE)} characters, over {MAX_LEN}"

    lowered = LINE.lower()
    missing = [beat for beat, needle in BEATS if needle not in lowered]
    assert not missing, "the line is missing: " + ", ".join(missing)

    # The turn is the clause after the em dash, so it must be the last thing said.
    turn = LINE.rsplit("\u2014", 1)[-1].strip()
    assert turn.endswith("I saw your hand."), f"the turn does not close the line: {turn!r}"


def main() -> None:
    check_line()

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)

    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
