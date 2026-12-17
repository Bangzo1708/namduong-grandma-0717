"""Explain a modern job to Grandma in one line."""

import os


LINE = (
    "Grandma, I do cybersecurity: I lock a company's doors, then stop "
    "everyone inside leaving the spare key under the mat for burglars."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
