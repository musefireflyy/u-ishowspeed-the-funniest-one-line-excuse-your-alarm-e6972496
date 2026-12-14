"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Writes one funny line, in the alarm clock's own voice, to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os

LINE = (
    "I rang at 7:00. You hit snooze nine times, called me names, and threw "
    "me at the wall — frankly, I was just respecting your boundaries."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
