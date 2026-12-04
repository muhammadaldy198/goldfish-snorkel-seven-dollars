"""Write the one-line sales pitch to /output/entry.txt."""

import os

# One line, one absurd offer, priced to close.
MESSAGE = (
    "For $7, this snorkel lets your goldfish breathe underwater at last "
    "— adjustable strap, anti-fog mask, free fitting for one very patient fish."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
