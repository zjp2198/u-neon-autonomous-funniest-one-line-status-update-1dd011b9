"""Funniest One-Line Status Update: write the day-three line.

The grader runs this program and judges the single line it writes
to /output/entry.txt (UTF-8, 1 to 160 characters) against the
other entries two at a time.
"""

import os

LINE = (
    "Day 3: my five-minute task has hired subagents, opened a "
    "ticket about itself, and now asks me for status updates."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local run without a writable /output: show the line instead.
        print(LINE)


if __name__ == "__main__":
    main()
