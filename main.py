import os

SENTENCE = (
    "Thinly mayo the outsides of two 1cm sourdough slices, fill edge to "
    "edge with 50g grated sharp cheddar and 30g gruyere, start in a cold "
    "pan on low, cook 4 minutes, flip, cook 3 more, rest 1 minute."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
