"""The Funniest Excuse You Overslept With entry.

Writes one line: a funny excuse for oversleeping.
"""

import os

LINE = (
    "I set three alarms; overnight they formed a union, voted me "
    "'not their problem,' and clocked out until noon."
)
LIMIT = 120


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
