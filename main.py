"""Your Fridge Light Saw Everything at 3 A.M.

Writes one fridge-light line (<= 160 characters) to /output/entry.txt
and prints it. Make.fun bounty entry.
"""

import os

# Spoken by the fridge light at 3 a.m., with the door open and the cake in hand.
LINE = (
    "That's the last slice of your sister's birthday cake, you're 'checking "
    "it's fresh' at 3 a.m., and tomorrow the dog gets blamed \u2014 he already knows."
)

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    assert len(LINE) <= 160, f"line is {len(LINE)} characters, over the 160 limit"
    assert LINE.strip(), "line must not be blank"

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)

    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
