"""One Pack, One Seriously Upgraded Bowl.

Writes one original upgraded instant-noodle recipe to /output/entry.txt.
Standard library only. Deterministic: no clock, no randomness, no network.
"""

import os

RECIPE = """Miso-butter black-vinegar bowl, one pack upgraded.
One pack chicken instant noodles, seasoning in. Broth boost: 1 tbsp white miso, 1 tbsp unsalted butter, 1 tsp black vinegar, 1 tsp chilli crisp. Protein: 1 egg, 6.5-min boil, peeled, halved; 4 slices deli ham, torn. Vegetables: 2 spring onions, sliced; 1 handful spinach. Topping: 1 tsp toasted sesame seeds.
Boil 500 ml water, high heat. Add noodles; cook 2 min 30 sec, stirring once. Stir in seasoning, miso and butter; simmer 30 sec, low heat. Off the heat, stir in vinegar and chilli crisp. Add spinach; stir 20 sec till wilted. Bowl it; top with egg, ham, spring onions, sesame.
Variations: swap ham for 3 tbsp tinned sweetcorn + 1 tsp sriracha; swap spinach for shredded cabbage + 1 tsp fish sauce.
Tips: 1) Add the butter off the boil so it emulsifies into the broth instead of splitting. 2) Cook noodles 30 sec short of packet time — they finish in the broth and stay springy, not soggy. 3) Taste broth first: vinegar wakes the miso up."""


def output_path():
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return entry_output
    for key in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(key)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main():
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    text = RECIPE
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError("recipe must be 1-1000 non-whitespace characters")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
