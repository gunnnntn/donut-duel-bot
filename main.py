"""Donut Duel entry: writes one donut recipe to /output/entry.txt.

Stdlib only. The recipe is a single string constant; the program writes it
to MAKEFUN_OUTPUT_DIR (or /output) as UTF-8 and chmods the file 0644.
"""

import os

RECIPE = """Brown-Butter Maple Ring Donuts (makes 8)

Dough: bread flour 300g, warm milk 150ml (40°C), instant yeast 7g, caster sugar 50g, fine salt 5g, 1 egg (50g), softened butter 40g.

1. Stir yeast and 10g sugar into the warm milk; rest 5 minutes until foamy.
2. Mix in flour, remaining sugar, salt and egg; knead 8 minutes until smooth, then knead in butter 4 minutes more.
3. Cover and proof 60 minutes until doubled in size.
4. Roll to 12mm thick; cut 8 rings with an 8cm cutter and a 3cm hole. Proof 30 minutes.
5. Fry in oil at 175°C (350°F), 60-75 seconds per side, until deep golden.
6. Drain on a rack for 2 minutes.

Maple glaze: brown 30g butter in a pan for 3 minutes until nutty; whisk with icing sugar 120g, maple syrup 40ml, warm milk 15ml and a pinch of salt. Dip warm donuts, sprinkle with 20g toasted chopped pecans, and rest 10 minutes to set.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print("Wrote %d characters to %s" % (len(RECIPE), path))


if __name__ == "__main__":
    main()
