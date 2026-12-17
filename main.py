import os

ENTRY = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 60g water, 180g cold milk, 12g simple syrup, 120g ice.
1. Sift matcha into a bowl, add 75°C water, and whisk briskly in a W motion for 20-30 seconds until smooth, lump-free and lightly frothy.
2. Stir syrup into milk in a tall glass, then add ice.
3. Pour matcha slowly over the ice so it layers on top; stir before drinking.
Tip: 75°C, never boiling—hotter water makes matcha bitter and dulls its umami."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
