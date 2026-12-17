"""Cron Job Confessions entry: one line, 119 characters, no trailing newline."""

import os

# Monthly birthday text, sent every minute: 43,200 birthdays in one month.
TEXT = "I sent Mom her monthly birthday text every minute; she's 43,200 now, still blowing out candles, and legally a landmark."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
