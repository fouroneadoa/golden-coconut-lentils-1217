"""Golden Coconut Lentils - Midnight Pantry Rescue Recipe Cards entry."""

CARD = """Golden Coconut Lentils in 18 Minutes (One Pot, No Soak)
Serves 2 | 18 min total, one pot
YOU NEED: 150g red lentils, rinsed; 400ml coconut milk; 350ml water; 1 tbsp oil; 1 small onion, diced; 2 garlic cloves, grated; 2 tsp curry powder; 1 tsp turmeric; 3/4 tsp salt; 100g frozen peas; 1 tbsp lemon juice.
METHOD
1. Oil, medium heat, 1 min. Onion 3 min until soft and sweet-smelling.
2. Garlic, curry powder, turmeric: stir 30 sec until dark gold, fragrant, not smoking.
3. Lentils, coconut milk, water, salt in. Simmer 10 min, stir twice, until collapsed, thick and gold.
4. Peas 2 min until bright green. Off heat, lemon in. Rest 1 min; sauce ribbons off spoon.
RESCUE: Too thick -> 60-90ml hot water. Bland -> 1/4 tsp salt + 1 tsp lemon; taste again.
SWAP: No coconut milk: 400ml water + 1 tbsp oil. Green lentils: 25 min + 150ml more water.
PRO TIP: Bloom spices in oil, acid only off heat: tastes like takeaway, costs less than the delivery fee."""


import os


def main() -> None:
    card = CARD
    assert 600 <= len(card) <= 1000, len(card)
    assert "\n" in card and len(card.splitlines()) >= 5
    assert card.strip()
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(card)
    print(f"wrote {path}: {len(card)} chars, {len(card.splitlines())} lines")


if __name__ == "__main__":
    main()
