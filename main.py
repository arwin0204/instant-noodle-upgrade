#!/usr/bin/env python3
"""Write one instant-noodle upgrade sentence to /output/entry.txt."""

import os

ENTRY = (
    "Drop an egg into the bubbling broth and swirl it into golden silk "
    "ribbons, then crown the bowl with chili oil for a rich, "
    "restaurant-grade finish."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
