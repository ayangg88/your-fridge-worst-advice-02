"""Your Fridge's Worst Advice — make.fun entry.

Writes one line of terrible advice from the fridge to /output/entry.txt.
Standard library only.
"""

import os

LINE = "I chilled your credit card in the crisper so it stops spending hot and learns to keep its cool at the checkout."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
