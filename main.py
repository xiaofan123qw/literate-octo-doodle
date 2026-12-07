"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes a single concrete Indonesian recipe to /output/entry.txt.
The recipe is checked against the competition's limits (1-1000
characters, not blank) before anything is written, so a bad edit
fails loudly instead of producing an invalid entry.
No network access is needed; runs in under a second.
"""

import os

MAX_CHARS = 1000

RECIPE = """Nasi Goreng — Indonesian Fried Rice (serves 2)

Heat 2 tbsp oil in a wok over high heat. Fry 1 egg sunny-side up for about 2 minutes, set aside. In the same wok, fry 3 sliced shallots, 3 minced garlic cloves and 1 sliced red chilli for 1 minute until fragrant. Add 150g diced chicken and 100g prawns; cook over high heat for 3 minutes until just done. Stir in 2 cups cold cooked jasmine rice, breaking up clumps. Add 2 tbsp kecap manis (sweet soy sauce), 1 tsp shrimp paste, 1 tsp soy sauce and a pinch of white pepper; toss 3 minutes over high heat until the rice is smoky and evenly dark. Taste and adjust salt. Serve topped with the fried egg, sliced cucumber, tomato and crispy shallots.

The wok's smoky heat, sweet kecap manis and salty shrimp paste give each grain a dark, caramelised edge, with a soft yolk to break over the top.
"""


def main() -> None:
    if not RECIPE.strip():
        raise ValueError("recipe must not be blank")
    if len(RECIPE) > MAX_CHARS:
        raise ValueError(f"recipe is {len(RECIPE)} characters, over the {MAX_CHARS} limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Grading reads the file as another user, so it must be world-readable.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
