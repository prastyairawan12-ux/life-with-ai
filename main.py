"""Write the one-line entry to /output/entry.txt (UTF-8, mode 0644)."""

import os

LINE = "My AI assistant ordered groceries from my sleep-talking; now we own forty bananas and a dream journal."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
