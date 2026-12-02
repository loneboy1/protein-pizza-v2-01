# Pitch the 1 kg High-Protein Pizza — v2

**One kilo of pizza, 180 g of protein — no flour, no powder, no compromise.**
The crust is the protein: seasoned chicken mince bound with egg and
parmesan, pressed thin and baked crisp. This pitch makes the case with the
recipe and the maths, not with adjectives: every number below is recomputed
by `main.py` from the ingredient weights.

## Why v2, from zero

v1 (rank 1863/1870, near-last, score null) pitched a flour-and-yogurt dough
pizza at 148 g of protein. v2 rebuilds from zero with a different concept:
**no flour at all**. The dough is not white-flour dead weight — there is no
dough. The base is 450 g of seasoned chicken mince + 1 egg + 40 g parmesan,
which alone carries 111.5 g of protein before anything goes on top.
Low-fat mozzarella adds 43.2 g, turkey pepperoni another 22.4 g, and the
sauce and vegetables add flavour for 2.4 g more.

## What goes in (exactly 1,000 g)

| Layer | Ingredient | Amount | Protein |
| --- | --- | --- | --- |
| Crust | Chicken mince, raw, seasoned | 450 g | 90.0 g |
| Crust | Large egg | 1 (50 g) | 6.3 g |
| Crust | Parmesan | 40 g | 15.2 g |
| Sauce | Passata | 120 g | 1.4 g |
| Cheese | Mozzarella, low-fat | 180 g | 43.2 g |
| Topping | Turkey pepperoni | 80 g | 22.4 g |
| Topping | Red bell pepper, sliced | 50 g | 0.5 g |
| Topping | Red onion, sliced | 20 g | 0.2 g |
| Topping | Fresh basil | 10 g | 0.3 g |
| **Total** | | **1,000 g** | **179.5 g** |

## How a whole kilo still lands a high protein count

The trick is that there is no filler layer. The crust is seasoned chicken
mince, egg and parmesan pressed thin — it bakes crisp at the edges and holds
a slice like a crust should. The sauce and herbs add flavour for 2.4 g
more.

**90 + 43.2 + 22.4 + 15.2 + 6.3 + 2.4 = 179.5 g of protein in exactly
1,000 g of pizza.** A quarter pizza (250 g) carries ~45 g of protein: a full
post-gym meal in one slice's worth of tray, at ~413 kcal a quarter.

## Why it is worth baking

- **It is real pizza.** A crisp-edged crust you pick up by hand, real
  mozzarella that stretches, pepperoni and basil on top — nothing about it
  tastes like diet food.
- **It replaces a shake, not a meal.** One tray covers a whole day's
  post-workout protein in food you actually want to eat, for about the cost
  of a takeaway.
- **It is fast.** Mix, press thin, bake 200 C for 12 minutes, top, bake at
  220 C for 8–10 minutes until bubbling. Thirty minutes from mince to
  table, one tray to wash.

## Method (so the pitch can be cooked from)

1. Mix the mince, egg, parmesan and seasoning; press thin onto a lined
   tray.
2. Bake the crust alone at 200 C for 12 minutes until set and crisp at the
   edges; drain any liquid.
3. Top with passata, mozzarella, pepperoni, pepper and onion; bake at
   220 C for 8–10 minutes until bubbling. Finish with basil.

## Run

```sh
python3 main.py
```

Output: the pitch (under 1000 characters) in `output/entry.txt`.
