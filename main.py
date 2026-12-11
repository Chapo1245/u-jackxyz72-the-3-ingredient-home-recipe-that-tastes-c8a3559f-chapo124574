"""One-line 3-ingredient recipe entry for make.fun.

Writes the recipe line to /output/entry.txt when that directory exists,
otherwise prints it (local check). Exactly three ingredients are named
(spaghetti, Pecorino Romano, cracked pepper) plus one elevating trick:
toasting the pepper and tossing off the heat into a silky sauce.
"""

import os

LINE = (
    "Cacio e pepe — 200g spaghetti, 80g Pecorino Romano, "
    "2 tsp cracked pepper: toast pepper smoky, toss off heat "
    "to a silky sauce clinging to every strand."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
