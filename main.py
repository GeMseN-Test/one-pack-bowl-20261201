# One Pack Bowl — peanut-lime laksa upgrade (931 chars)
# The entry is one recipe text: a single pack of chicken instant
# noodles rebuilt as a peanut-lime laksa bowl. This program only
# writes that text to a file; nothing is cooked or bought.

import os

# The recipe, kept as short string pieces so no line gets long.
# Joined, the pieces spell the final entry character for character.
RECIPE = (
    "One-Pack Peanut-Lime Laksa Bowl. 1 pack chicken instant "
    "noodles, 500 ml water. Broth boost: 1 tbsp smooth peanut "
    "butter (15 g), 1 tsp chilli sauce, 1 tsp soy sauce. "
    "Protein: 60 g thin-sliced chicken breast. Veg: 40 g "
    "chopped bok choy, 30 g raw bean sprouts. Egg: 1, poached. "
    "Toppings: 1 tbsp fried shallots, 1 spring onion, 2 "
    "bird's-eye chillies, 1/2 lime. 1) Boil 500 ml water on "
    "high; whisk seasoning + peanut butter into 3 tbsp hot "
    "water until smooth, then stir in. 2) Add chicken; simmer "
    "2 min on medium. 3) Add noodles and bok choy; cook 2 min. "
    "4) Crack the egg into the broth, cover, poach 2 min on low "
    "so the yolk stays runny. 5) Serve over sprouts, squeeze in "
    "lime, top with shallots, spring onion, chilli. Variations: "
    "3 sliced fish balls instead of chicken; vegan with 60 g "
    "tofu, no egg. Tips: temper peanut butter first or it "
    "clumps; noodles last so they stay springy; lime at the "
    "table, never boiled, keeps broth bright."
)

ENTRY = RECIPE


def write_entry() -> str:
    """Check the entry against the sealed gate, then write it out."""
    text = ENTRY
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} characters, gate wants 1-1000")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return target


def main() -> None:
    target = write_entry()
    print(f"wrote {target}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
