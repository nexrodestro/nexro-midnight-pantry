#!/usr/bin/env python3
"""Write one midnight pantry recipe card to the output path."""

import os
import sys

CARD = """CRISPY KECAP-BUTTER EGG RICE (1 pan, 8 min, serves 1)
Cold rice, sweet soy, soft egg: salty, caramel-sweet, chilli-warm.
Need: 250g cold cooked rice (1 1/2 cups), 2 eggs, 1 Tbsp butter/oil, 2 garlic cloves sliced, 1 1/2 Tbsp kecap manis (sweet soy), 1 tsp soy sauce, 1 tsp sambal/chilli flakes, 1/2 cup frozen peas, pinch salt.
1. Break up rice clumps with a fork (cold rice crisps; warm rice steams). Medium-high: melt butter, spread rice flat, press down, leave 3 min untouched for a crisp bottom. Scatter peas over to thaw in the steam.
2. Push rice aside. In the gap fry garlic 20 sec, crack in eggs + salt, scramble loosely 45 sec; fold in while glossy.
3. Drizzle kecap, soy, sambal around the hot pan edge. Toss 30 sec until grains shine.
No kecap? 1 Tbsp soy + 2 tsp sugar instead. Eat from the pan.
Pro tip: sauce hitting bare hot metal caramelises in seconds, giving wok depth without burning sugar through the rice."""


def main() -> int:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CARD + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
