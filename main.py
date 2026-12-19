"""Top Layer Rescue: three steps, no stirring, no smoke."""
import os

STEPS = """1) Never stir: spoon only the pale top rice into a clean bowl, leaving every dark grain behind.
2) Cover with a damp towel and one bread slice for 10 minutes; the bread drinks the smoke.
3) Fluff with 1 tsp butter, a pinch of salt and 3 drops of lemon; serve at once."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(STEPS.strip() + "\n")


if __name__ == "__main__":
    main()
