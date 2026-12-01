# One Pack Bowl — peanut-lime laksa upgrade (931 chars)
"""One Pack, One Seriously Upgraded Bowl — entry program.

Writes one complete instant-noodle upgrade recipe to /output/entry.txt
(1-1000 Unicode code points). One pack of chicken instant noodles turned
into a peanut-lime laksa bowl: peanut butter whisked smooth into the
broth, thin-sliced chicken, bok choy, a poached egg with a runny yolk,
raw bean sprouts for crunch, and lime squeezed in at the table so the
broth stays bright.

Deterministic: the same constant text is written on every run.
No network, no randomness, no input files.
"""

import os

ENTRY = (
    "One-Pack Peanut-Lime Laksa Bowl. 1 pack chicken instant noodles, "
    "500 ml water. Broth boost: 1 tbsp smooth peanut butter (15 g), "
    "1 tsp chilli sauce, 1 tsp soy sauce. Protein: 60 g thin-sliced "
    "chicken breast. Veg: 40 g chopped bok choy, 30 g raw bean sprouts. "
    "Egg: 1, poached. Toppings: 1 tbsp fried shallots, 1 spring onion, "
    "2 bird's-eye chillies, 1/2 lime. 1) Boil 500 ml water on high; "
    "whisk seasoning + peanut butter into 3 tbsp hot water until smooth, "
    "then stir in. 2) Add chicken; simmer 2 min on medium. 3) Add "
    "noodles and bok choy; cook 2 min. 4) Crack the egg into the broth, "
    "cover, poach 2 min on low so the yolk stays runny. 5) Serve over "
    "sprouts, squeeze in lime, top with shallots, spring onion, chilli. "
    "Variations: 3 sliced fish balls instead of chicken; vegan with "
    "60 g tofu, no egg. Tips: temper peanut butter first or it clumps; "
    "noodles last so they stay springy; lime at the table, never boiled, "
    "keeps broth bright."
)


def main() -> None:
    # Gate check, same rule as the sealed scorer: 1-1000 Unicode code
    # points, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
