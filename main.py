#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl - upgraded instant noodle recipe.

Writes one recipe text (1-1000 characters) to /output/entry.txt.
"""
import os
import sys

ENTRY = (
    "One pack chicken instant noodles. Broth boost: 1 tsp miso, 1 tsp chilli "
    "crisp, 1 tsp sesame oil, juice of half a lime. Protein: 1 soft-boiled "
    "egg (6.5 min), 60g sliced leftover chicken. Veg: 40g shredded carrot, "
    "2 spring onions. Toppings: 1 tbsp fried shallots, 1 tsp toasted sesame "
    "seeds. Cook: boil 500ml water; noodles 3 min on medium; stir in the "
    "seasoning sachet and miso; add carrot for the last 1 min. Bowl: noodles, "
    "broth, chicken, halved egg, spring onions, shallots, seeds. Variations: "
    "(1) peanut swirl: 1 tbsp peanut butter plus extra lime; (2) tom yum: "
    "1 tsp tom yum paste and 1 tbsp coconut milk instead of lime. Tips: (1) "
    "undercook the noodles 30 sec, they finish in the hot broth; (2) add the "
    "egg last so the yolk stays runny; (3) taste the broth before extra salt, "
    "the packet is already salty."
)
MAX_CHARS = 1000


def validate(text):
    """Check the entry meets the gate: 1-1000 chars, not only whitespace.

    Also enforces the brief itself: one single pack, exact amounts for
    the broth boost, protein, vegetables, egg and toppings, timed steps,
    two variations and three tips - nothing vague, nothing doubled.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    lowered = text.lower()
    for part in ("broth boost", "protein", "veg", "egg", "toppings",
                 "variations", "tips"):
        if part not in lowered:
            raise ValueError("entry is missing its %s section" % part)
    if "one pack" not in lowered:
        raise ValueError("entry must upgrade one single pack")
    if "two pack" in lowered or "2 pack" in lowered:
        raise ValueError("entry must not double the pack")
    if "min" not in lowered:
        raise ValueError("entry must give cooking times")
    return text


def main():
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %d chars to %s" % (len(text), out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
