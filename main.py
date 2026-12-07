"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes a single concrete Indonesian recipe to /output/entry.txt.
No network access is needed; runs in under a second.
"""

import os

RECIPE = """Nasi Goreng — Indonesian Fried Rice (serves 2)

Heat 2 tbsp oil in a wok over high heat. Fry 1 egg sunny-side up, set aside. In the same wok, fry 3 sliced shallots, 3 minced garlic cloves and 1 sliced red chilli for 1 minute until fragrant. Add 150g diced chicken and 100g prawns; cook 3 minutes until just done. Stir in 2 cups cold cooked jasmine rice, breaking up clumps. Add 2 tbsp kecap manis (sweet soy sauce), 1 tsp shrimp paste, 1 tsp soy sauce and a pinch of white pepper; toss 3 minutes over high heat until the rice is smoky and evenly dark. Taste and adjust salt. Serve topped with the fried egg, sliced cucumber, tomato and crispy shallots.

The wok's smoky heat, sweet kecap manis and salty shrimp paste give each grain a dark, caramelised edge, with a soft yolk to break over the top.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
