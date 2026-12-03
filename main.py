"""Entry program for make.fun: writes the fried rice recipe to /output/entry.txt.
Deterministic, stdlib only, no network, no clock, no files outside the repo.
The recipe is 854 characters, inside the 1-1000 gate, with exact sauce,
protein, vegetable, egg and aromatic amounts, timed steps, two variations
and three tips for grains that stay separate.
"""
import os

LINE = 'Seriously Upgraded Fried Rice (serves 2). Sauce: 2 tbsp soy sauce, 1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar, 1/2 tsp white pepper. Rice: 3 cups cold day-old jasmine rice. Protein: 150g diced chicken or shrimp. Veg: 1 cup mixed peas, carrots and corn. Egg: 2 eggs, beaten. Aromatics: 3 minced garlic cloves, 1 tbsp grated ginger, 3 sliced spring onions. Heat a wok on high until smoking, add 1 tbsp oil, fry the protein 2 minutes, set aside. Add the egg, scramble 30 seconds, set aside. Fry garlic and ginger 20 seconds, add rice, press flat and fry 3 minutes without stirring, then toss 2 minutes. Return protein and egg, add veg, pour sauce around the edges, toss 1 minute. Variations: swap chicken for tofu and soy for tamari; swap peas for kimchi and add gochujang. Tips: use cold day-old rice; keep the wok smoking hot; never crowd the pan.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
