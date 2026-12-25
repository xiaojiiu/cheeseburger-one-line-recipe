"""Screaming Griddle: a one-line cheeseburger recipe.

The recipe is one line, at most 160 characters: a thin smashed patty,
melted American cheese, and the classic fast-food toppings in order.
Salt first, cheese while it sizzles: that is the whole trick.
Running this file writes that line to /output/entry.txt for judging.
"""

import os

LINE = (
    "Smash a salted beef patty thin on a screaming griddle, melt "
    "American cheese over it, and stack on a toasted bun with pickles, "
    "diced onion, ketchup and mustard."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
