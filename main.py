"""Write the houseplant's one-line review of its caretaker."""

import os

REVIEW = (
    "★★★★☆ — Apologized for my 11 dry days, "
    "then carefully watered the fake fern beside me twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
