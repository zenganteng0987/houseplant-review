"""Write the houseplant's one-line review of its caretaker to /output/entry.txt."""

import os

REVIEW = (
    "★★★☆☆ — Bought me a $40 pot, forgot water for 10 days: "
    "beautiful house, no plumbing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
