import os

recipe = """One Pound, One Perfect Banana Cake
Bake at 175C / 350F. Pan: 23cm / 9in loaf tin, buttered.

Ingredients (1 lb / 454 g each):
- 1 lb (454 g) very ripe bananas, well mashed
- 1 lb (454 g) soft unsalted butter
- 1 lb (454 g) granulated sugar
- 1 lb (454 g) large eggs
- 1 lb (454 g) all-purpose flour

Cream butter and sugar for 5 minutes until light and pale. Beat in eggs one by one thoroughly. Fold in mashed bananas, then gently fold in flour. Pour into the prepared tin.

Bake 55 to 60 minutes until a wooden skewer inserted in the center comes out clean. Cool in the tin 15 minutes, then transfer to a wire rack.

Golden caramelised edges frame a moist crumb with rich caramel notes and pure banana sweetness.

Variations:
1. Fold in 150g toasted chopped pecans.
2. Brush warm cake with dark rum.

Tips:
1. Moist crumb: use jet-black overripe bananas for moisture.
2. Even rise: warm butter and eggs for emulsion.
3. Banana flavour: mash thoroughly for distribution."""

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(recipe)
