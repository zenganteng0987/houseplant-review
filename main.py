"""Write the houseplant's one-line review of its caretaker to /output/entry.txt."""

import os

REVIEW = (
    "★★★☆☆ — Bought me a $40 pot, forgot water for 10 days: "
    "beautiful house, no plumbing."
)

MAX_CHARS = 199


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("review must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError("review exceeds 199 characters")
    if "\n" in text:
        raise ValueError("review must be one line")
    return text


def main() -> None:
    review = validate(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(review)


if __name__ == "__main__":
    main()
