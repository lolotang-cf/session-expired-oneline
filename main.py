"""Session expired one-liner — make.fun entry.

Writes the single entry line to /output/entry.txt (UTF-8, no trailing
newline) for the u-azazex session-expired one-line bounty.
"""

import os

LINE = (
    "Your session has expired, and for your security, everything you "
    "typed in the last 40 minutes has been safely discarded."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
