"""Writes the standup one-liner entry to /output/entry.txt."""
import os

LINE = (
    "Yesterday I shipped the fix, today I'm chasing the bug it revealed, "
    "and I'm blocked on a human saying 'looks good' — my roadmap, held "
    "hostage by two words."
)


def main() -> None:
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
