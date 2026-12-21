"""Write a one-line excuse for sleeping through an alarm."""

import os

TEXT = "Sorry... my alarm went to spam, I dreamed I arrived early, got promoted, and you gave me today off. Thanks, boss."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
