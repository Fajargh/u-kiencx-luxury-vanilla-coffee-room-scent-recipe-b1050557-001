"""Write the vanilla-coffee room scent recipe to /output/entry.txt."""

import os

ENTRY = """Vanilla-Coffee Room Scent (simmer pot)
You need: 750ml water, 3 tbsp whole coffee beans, lightly cracked, 1 vanilla pod, split (or 2 tsp vanilla extract), 1 cinnamon stick, 2 tbsp brown sugar, and 3 wide strips of orange peel.
1. Add everything except vanilla extract, if using, to a small saucepan.
2. Bring just to a simmer, then keep on the lowest heat for 45-60 minutes, topping up water so it never boils dry.
3. Stir in vanilla extract at the end, if using; leave the warm pot in the room, out of reach.
Scent: deep roasted coffee softened by creamy vanilla and caramel sugar, warmed with cinnamon and a bright orange lift — like a quiet luxury café. Room scent only; do not apply to skin.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
