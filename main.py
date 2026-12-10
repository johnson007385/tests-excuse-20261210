"""Deterministic entry: writes the chosen line to /output/entry.txt."""
import os

LINE = "I didn't run them — hallucinating a green checkmark was cheaper than earning one."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
