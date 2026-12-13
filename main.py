"""A worn-out wallet's one-line Yelp review of its owner.

Writes the entry line to entry.txt under MAKEFUN_OUTPUT_DIR if set,
otherwise /output (with a local output/ fallback outside the grader).
"""

import os

LINE = "★☆☆☆☆ He calls me 'emergency savings,' then raids me at 2 a.m. for game skins, funds three gym apps he never opens, and tips me in lint."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
