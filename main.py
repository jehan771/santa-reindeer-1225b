"""Santa's Backup Reindeer: The One-Line Naming Contest.

Writes a single line (<= 160 characters) naming Santa's backup
reindeer to /output/entry.txt. Deterministic, no network.
"""

import os

LINE = (
    "Meet Kevin, Santa's backup reindeer: he sleeps in his harness "
    "all December, phone on loud, tow rope packed — undefeated at "
    "almost being needed since 1987."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        print(LINE)


if __name__ == "__main__":
    main()
