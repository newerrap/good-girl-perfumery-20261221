#!/usr/bin/env python3
"""Write the make.fun bounty entry: an inspired-by Good Girl kitchen perfume recipe."""
import os

RECIPE = (
    "Good Girl-inspired kitchen perfume (DIY). An interpretation of its public "
    "notes - not the original formula.\n"
    "\n"
    "Notes: bright tuberose + jasmine sambac floral heart, coffee and cacao in the "
    "middle, sweet almond, tonka and vanilla base.\n"
    "\n"
    "30.0g batch (kitchen scale, 0.1g):\n"
    "- 24.0g perfumer's alcohol (solvent/carrier only, not a scent note)\n"
    "- 1.2g tuberose fragrance oil\n"
    "- 1.0g jasmine sambac\n"
    "- 0.9g coffee\n"
    "- 0.8g almond\n"
    "- 0.8g tonka bean\n"
    "- 0.7g cacao\n"
    "- 0.6g vanilla\n"
    "Concentrate 6.0g = 20%.\n"
    "\n"
    "Steps: sanitise the bottle. Weigh base notes first (tonka, cacao, vanilla), "
    "then the floral heart (tuberose, jasmine sambac), then coffee and almond. "
    "Add alcohol last. Cap and shake well. Macerate 14 days in a dark, cool place, "
    "shake daily during the first week; rest before use.\n"
    "\n"
    "Safety: cosmetic-grade skin-safe oils only - never raw bitter-almond oil. "
    "Keep from flame, eyes, broken skin. Label and date the bottle. Patch test: dab "
    "inner elbow, wait 24h; stop and wash off if red or itchy."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, f"recipe length {len(RECIPE)} out of range"
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {len(RECIPE)} chars to {out}")


if __name__ == "__main__":
    main()