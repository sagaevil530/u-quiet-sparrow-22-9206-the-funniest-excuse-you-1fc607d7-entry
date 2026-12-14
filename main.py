"""Write the one-line oversleeping excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry, my rooster unionized overnight; he won't crow before nine "
    "without overtime, weekends off, and a tiny hard hat."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

