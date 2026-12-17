"""Houseplant complaint entry: writes the entry text to /output/entry.txt."""

# One line, under the 160-character gate.
ENTRY = "It's been 7 days: I dropped my last green leaf at 6:04 a.m. as evidence, the cactus is a witness, and even the windowsill whispered, 'Water. Now.'"


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
