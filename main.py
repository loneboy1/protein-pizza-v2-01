#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza v2 — weight + protein verification.

v1 (rank 1863/1870, near-last, score null) pitched a flour-and-yogurt
dough pizza at 148 g of protein. v2 rebuilds from zero with a different
concept entirely: NO FLOUR AT ALL. The crust is the protein — seasoned
chicken mince bound with egg and parmesan, pressed thin and baked crisp —
so the whole kilo carries ~180 g of protein with no protein powder. The
pitch makes one claim and this program recomputes it from the ingredient
weights, so the pitch never states a number the recipe cannot back up.

Nutrition values are USDA-style per-100-g:
  chicken mince, raw 20.0 g protein, 8.0 g fat, 150 kcal
  large egg 12.6 g protein, 0.7 g carbs, 9.5 g fat, 143 kcal
  parmesan 38.0 g protein, 3.0 g carbs, 28.0 g fat, 420 kcal
  passata 1.2 g protein, 5.0 g carbs, 0.2 g fat, 30 kcal
  mozzarella, low-fat 24.0 g protein, 2.0 g carbs, 13.0 g fat, 250 kcal
  turkey pepperoni 28.0 g protein, 1.0 g carbs, 18.0 g fat, 280 kcal
  red bell pepper 0.9 g protein, 6.0 g carbs, 0.3 g fat, 31 kcal
  red onion 1.1 g protein, 9.3 g carbs, 0.1 g fat, 40 kcal
  fresh basil 3.2 g protein, 2.6 g carbs, 0.6 g fat, 23 kcal

Run: python3 main.py
"""

import os
import re

# --- Entry text (<=1000 chars): the pitch ---
ENTRY = (
    "One kilo of pizza, 180g protein - no flour, no powder, no compromise. "
    "The crust is the protein: 450g seasoned chicken mince + 1 egg + 40g parmesan, pressed thin and baked crisp. "
    "On top: 120g passata, 180g low-fat mozzarella, 80g turkey pepperoni, 50g red pepper, 20g red onion, 10g basil. "
    "Total: exactly 1000g. "
    "The math: mince 90g + mozzarella 43.2g + pepperoni 22.4g + parmesan 15.2g + egg 6.3g + sauce and veg 2.4g = 179.5g protein - "
    "every layer earns its place, so a quarter pizza (250g) carries ~45g protein, a full post-gym meal. "
    "Press, bake 200C 12min, top, bake 220C 8-10min till bubbling. "
    "Why bake it: it eats like a cheat meal and fuels like a meal plan - real pizza, real protein, one tray, zero guilt."
)

# --- Ingredients: qty in g, values per 100 g ---
# name: (qty, protein, carbs, fat, kcal)
INGREDIENTS = {
    "chicken mince, raw": (450.0, 20.0, 0.0, 8.0, 150.0),
    "large egg": (50.0, 12.6, 0.7, 9.5, 143.0),
    "parmesan": (40.0, 38.0, 3.0, 28.0, 420.0),
    "passata": (120.0, 1.2, 5.0, 0.2, 30.0),
    "mozzarella, low-fat": (180.0, 24.0, 2.0, 13.0, 250.0),
    "turkey pepperoni": (80.0, 28.0, 1.0, 18.0, 280.0),
    "red bell pepper": (50.0, 0.9, 6.0, 0.3, 31.0),
    "red onion": (20.0, 1.1, 9.3, 0.1, 40.0),
    "fresh basil": (10.0, 3.2, 2.6, 0.6, 23.0),
}


def totals():
    weight = protein = carbs = fat = kcal = 0.0
    for _name, (qty, p, c, f, k) in INGREDIENTS.items():
        weight += qty
        protein += qty / 100 * p
        carbs += qty / 100 * c
        fat += qty / 100 * f
        kcal += qty / 100 * k
    return weight, protein, carbs, fat, kcal


def main():
    weight, protein, carbs, fat, kcal = totals()

    print("== Pitch the 1 kg High-Protein Pizza v2 — verified numbers ==")
    for name, (qty, p, c, f, k) in INGREDIENTS.items():
        print(f"  {name}: {qty:.0f}g -> "
              f"{qty / 100 * p:.2f}g protein, {qty / 100 * k:.1f} kcal")
    print(f"Total weight: {weight:.0f} g")
    print(f"Total protein: {protein:.1f} g  |  per quarter (250 g): {protein / 4:.1f} g")
    print(f"Total carbs: {carbs:.1f} g  |  Total fat: {fat:.1f} g")
    print(f"Total calories: {kcal:.1f} kcal  |  per quarter: {kcal / 4:.0f} kcal")

    # --- Assertions: these must match README.md and the entry text ---
    assert weight == 1000.0, f"total weight {weight} != 1000"
    assert abs(protein - 179.53) < 0.05, f"protein {protein}"
    assert abs(kcal - 1650.3) < 0.5, f"kcal {kcal}"
    assert round(protein) == 180, f"rounded protein {round(protein)} != 180"
    assert round(protein / 4) == 45, f"protein/quarter {protein / 4} != 45"
    print("All assertions passed — README numbers verified.")

    # --- Cross-check: the pitch's stated protein must match ---
    stated_total = float(re.search(r"(\d+)g protein - no flour", ENTRY).group(1))
    assert stated_total == round(protein), (
        f"pitch states {stated_total}g protein but computed {protein:.2f}g"
    )
    stated_sum = float(re.search(r"= (\d+\.\d+)g protein", ENTRY).group(1))
    assert abs(stated_sum - protein) < 0.1, (
        f"pitch equation gives {stated_sum}g but computed {protein:.2f}g"
    )
    stated_quarter = int(re.search(r"carries ~(\d+)g protein", ENTRY).group(1))
    assert stated_quarter == round(protein / 4), (
        f"pitch states {stated_quarter}g/quarter but computed {protein / 4:.2f}g"
    )

    # --- Write the entry: the pitch, 1-1000 chars ---
    assert 1 <= len(ENTRY) <= 1000, f"entry {len(ENTRY)} chars, must be 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip verification: the written entry must read back byte-identical.
    with open(entry_path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "round-trip verification failed"
    print(f"entry written: {len(ENTRY)} chars -> {entry_path}")


if __name__ == "__main__":
    main()

