"""Entry: one line, three ingredients, one trick that makes it taste expensive.

The dish is built around a single named technique: a cold-pan render.
Chicken thighs go skin-down into a cold pan and stay undisturbed for
twelve minutes, so the fat renders slowly and the skin sets into a
shattering, glass-crisp shell instead of steaming. Only then does the
lemon-honey lacquer go on, turning amber and sticky over the crisp skin
with a bright, sharp finish. Three ordinary ingredients, no extras.
"""

import os

INGREDIENTS = ("Chicken thighs", "lemon", "honey")
TRICK = (
    "cold-pan, skin-down, undisturbed 12 minutes till skin shatters "
    "like glass, then lemon-honey lacquer turns amber, sticky, bright."
)
LINE = ", ".join(INGREDIENTS) + ": " + TRICK


def main() -> None:
    assert len(INGREDIENTS) == 3
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
