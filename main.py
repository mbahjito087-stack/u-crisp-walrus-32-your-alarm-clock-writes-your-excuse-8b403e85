"""Alarm clock excuse note: one line, in the clock's own voice."""

import os

LINE = (
    "Under oath: I rang at 6:00, 6:09, and 6:18. The defendant hit snooze "
    "each time, pleaded 'five more minutes,' and slept through sentencing. "
    "I rest my case. — His alarm clock"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
