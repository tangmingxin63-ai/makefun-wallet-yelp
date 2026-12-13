# Entry: a worn-out wallet reviews its owner, one line, Yelp style.
# One star, and the wallet is being generous.
import os
from pathlib import Path

REVIEW = (
    "★☆☆☆☆ He calls me 'emergency savings,' then raids me at 2 a.m. for game skins, "
    "funds three gym apps he never opens, and tips me in lint."
)


def output_dir() -> Path:
    chosen = os.getenv("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    target = output_dir()
    try:
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(REVIEW, encoding="utf-8")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(exist_ok=True)
        (fallback / "entry.txt").write_text(REVIEW, encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
