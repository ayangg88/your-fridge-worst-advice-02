"""Fridge's worst advice: chill the credit card in the crisper so the
spending cools down — a one-line tip, delivered in the fridge's own voice."""

from pathlib import Path

ADVICE = "I chilled your credit card in the crisper so it stops spending hot and learns to keep its cool at the checkout."

TARGET = Path("/output/entry.txt")


def main() -> None:
    text = ADVICE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be between 1 and 280 characters")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
