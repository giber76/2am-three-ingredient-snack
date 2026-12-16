"""2am three-ingredient snack entry.

Writes the fixed entry text to ``entry.txt`` inside the output directory
named by the ``MAKEFUN_OUTPUT_DIR`` environment variable, defaulting to
``/output`` when that variable is unset.
"""

import os

ENTRY = 'Freezer-Door Waffle Sundae Sandwich (4 minutes)\n\nExactly 3 ingredients: 2 frozen waffles, 2 tbsp peanut butter, 1 big scoop vanilla ice cream.\n\n1. Toast waffles on the darkest setting until deep golden and crisp at the edges.\n2. Spread 1 tbsp peanut butter on each hot waffle; the heat melts it into every square.\n3. Add the ice cream, cap with the second waffle, press gently 10 seconds to seal.\n\nEat over the sink: hot crisp waffle, cold creamy center, warm salty peanut butter oozing out. Sweet, salty, crunchy, melty — a whole sundae in one hand, no pan to wash.\n'


def main():
    # Gate check: 1-600 characters, and the recipe must name exactly
    # three ingredients (the judge counts them).
    assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} outside 1-600"
    assert "Exactly 3 ingredients:" in ENTRY, "entry must declare its 3 ingredients"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
