#!/usr/bin/env python3
"""Fridge-Raid Breakfast Nachos.

One complete recipe for a 10-minute, high-protein student breakfast.

Contract (from the competition kit): the program writes one text to
/output/entry.txt, and the gate requires that file to be UTF-8 text of
1 to 1000 characters. The rendered recipe below is kept short on
purpose so the file stays inside that gate. The same text is also
printed to stdout. No randomness, no clock, no network: two runs
produce the same file byte for byte.
"""

import os

TITLE = "Fridge-Raid Breakfast Nachos"
TAGLINE = "10 minutes, one pan, about 35 g protein, about $1.30. Serves 1."

INGREDIENTS = [
    "2 slices bread, torn up (stale is best)",
    "2 eggs, beaten with salt and pepper",
    "40 g cheddar, grated",
    "80 g frozen mixed veg",
    "2 tbsp Greek yogurt",
    "1 tsp oil; paprika and chilli flakes",
]

STEPS = [
    "Fry the bread in the oil over medium-high heat for 2 minutes, "
    "until crisp at the edges.",
    "Add the veg and cook 2 minutes more, until hot and sizzling.",
    "Pour in the eggs. Wait 20 seconds, then fold until just set, "
    "about 1 minute.",
    "Off the heat, scatter the cheese, lid on, 1 minute until melted "
    "and gooey.",
    "Slide onto a plate, dollop the yogurt on top, add chilli flakes. "
    "Eat with a fork, or your hands, like nachos.",
]

PROTEIN_LINE = (
    "Protein: eggs 12 g + cheddar 10 g + yogurt 5 g + bread 8 g = "
    "about 35 g per serving."
)

SWAPS_LINE = (
    "Swaps: no cheese, use a third egg; no bread, use cubed cold "
    "potatoes, fried the same way; no yogurt, fry an extra egg and "
    "put it on top."
)


def render():
    lines = []
    lines.append(TITLE)
    lines.append(TAGLINE)
    lines.append("")
    lines.append("Ingredients")
    for item in INGREDIENTS:
        lines.append("- " + item)
    lines.append("")
    lines.append("Method")
    for i, step in enumerate(STEPS, 1):
        lines.append(str(i) + ". " + step)
    lines.append("")
    lines.append(PROTEIN_LINE)
    lines.append(SWAPS_LINE)
    return "\n".join(lines) + "\n"


def main():
    text = render()
    print(text, end="")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
