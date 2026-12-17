import os

ENTRY = """Velvet Vanilla Espresso Room Simmer

Ingredients: 750 ml water; 14 g (2 tbsp) coffee beans, lightly cracked; 1 vanilla pod (3 g), split and scraped; 5 g (1 tsp) dark brown sugar; 1 cinnamon stick (5 cm); 2 orange-peel strips (5 cm, no pith); 0.5 g (1/8 tsp) salt.

1. Toast beans in a dry pan 60 seconds until fragrant, not smoking.
2. Add water, sugar, cinnamon, peel and salt. Boil, then simmer uncovered on lowest heat 15 minutes.
3. Off heat, stir in vanilla seeds and pod; cover 5 minutes. Simmer gently again, adding 100 ml hot water every 30 minutes, up to 3 hours. Discard same day.

Scent: deep espresso melted into creamy vanilla, warm caramel beneath, bright orange above — a quiet luxury café. Room only: do not drink, do not apply to skin, never leave unattended."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
