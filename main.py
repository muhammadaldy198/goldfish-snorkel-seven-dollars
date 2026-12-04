"""Goldfish snorkel pitch, written straight to the entry file."""

import os

# The buyer needs it least; the offer still has to close.
# Price first, fittings second, dignity last.
# One line out, nothing else.
MESSAGE = (
    "Only $7: a snorkel sized for your goldfish, "
    "with an adjustable strap and anti-fog mask, "
    "so it can finally breathe underwater "
    "like it means it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
