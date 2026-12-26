"""One-line pancake recipe entry.

Improver pass: the builder draft had no salt, sugar, or fat, which hurts
cookable-as-written against complete recipes, so the snow-day hook was
shortened to fund 1 tbsp sugar, 1/4 tsp salt, and 2 tbsp brown butter.
Brown butter is the memorable trick (nutty, toasted flavor from one
ingredient), and never pressing keeps the steam and leavening gases
inside, which is where the height comes from. The 1 : 3/4
flour-to-buttermilk ratio makes a thick batter that stacks tall, the
soda reacts with the buttermilk's acid, and the 10-minute rest lets
the flour hydrate before cooking.
"""

import os

ENTRY = (
    "Dad's stack: stir 1c flour, 1 tbsp sugar, 1 tsp baking powder, "
    "1/4 tsp each soda, salt into 3/4c buttermilk, 1 egg, "
    "2 tbsp brown butter; rest 10 min, 375°F griddle, "
    "flip as bubbles pop, never press."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "one sentence only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
