"""Write the one-line ramen recipe to /output/entry.txt."""

import os

LINE = (
    "Render chicken skin crisp, simmer thighs and kombu 40 min, whisk 30ml "
    "soy-mirin tare and skin oil into 350ml broth, add 90-sec alkaline "
    "noodles, shredded meat, 6.5-min egg, scallions, crackling skin."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.endswith(".")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
