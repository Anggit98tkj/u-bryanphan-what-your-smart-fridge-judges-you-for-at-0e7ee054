import os

ENTRY = "Fourth 2 AM opening under my cold glow: I'm not a slot machine, and leftovers don't jackpot into pizza."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
