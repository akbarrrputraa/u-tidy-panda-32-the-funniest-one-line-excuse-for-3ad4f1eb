"""Write the one-line excuse entry to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late — my cat fell asleep on both my warm shoes, she's "
    "unblinking, and my 9 a.m. meeting apparently needs approval from a "
    "tiny furry landlord."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
