"""Entry program: writes the contest entry text to /output/entry.txt."""
import os

ENTRY = "It's been a week. The cactus is offering me loans. Water. Please."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
