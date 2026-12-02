import os

recipe = """One Pound, One Perfect Banana Cake
Oven: 175 C / 350 F. Pan: 23cm / 9in loaf tin, buttered.
Ingredients (each exactly 1 lb / 454 g):
- 1 lb (454 g) unsalted butter, softened
- 1 lb (454 g) granulated white sugar
- 1 lb (454 g) fresh eggs (about 8), room temp
- 1 lb (454 g) all-purpose flour
- 1 lb (454 g) very ripe speckled bananas, mashed

Cream butter and sugar for 5 minutes until pale and fluffy. Beat in eggs one by one. Gently fold in flour and mashed bananas until combined. Pour into tin. Bake 55-60 minutes until a skewer comes out clean. Cool 20 minutes in pan.
Golden tender crumb, rich butter aroma, and deep natural banana sweetness.

Variations:
1. Fold 100g toasted pecans into the batter.
2. Brush warm baked cake with dark rum.

Tips:
1. Moist crumb: Pull when skewer shows moist crumbs, never wet batter.
2. Even rise: Use room temp eggs and butter so emulsion holds.
3. Banana flavour: Choose heavily speckled, soft black bananas."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(recipe)

length = len(recipe)
print(f"Character count: {length}")
print(recipe)
