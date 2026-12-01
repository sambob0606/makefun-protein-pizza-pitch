import os

TEXT = (
    "Bake the kilo that eats like pizza, not penance, with supermarket staples: 420g crust from 260g bread flour "
    "and 150g 0% Greek yogurt; 90g garlicky tomato sauce; 150g mozzarella and 40g Parmesan; 300g toppings—230g "
    "grilled chicken, 40g turkey pepperoni, 30g peppers/onion. The protein is visible: crust 46g, cheese 47g, "
    "chicken/pepperoni 79g, sauce/veg 3g, about 175g total or 22g a slice. Roll on parchment, bake at your hottest "
    "home-oven setting till the rim blisters, rest two minutes, and slice: crisp edge, saucy middle, real cheese pull."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = "."
    assert 1 <= len(TEXT) <= 600
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
