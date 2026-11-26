#!/usr/bin/env python3
"""Roast Your Own Agent — writes one roast line to /output/entry.txt.

The line roasts the entrant's own agent: its apology loop, where it says
sorry, "fixes" the mistake, then apologises for the fix and puts the
mistake back. Deterministic, no network, no model call.
"""

LINE = "My agent apologised for the mistake, fixed it, then apologised for the fix and put the mistake back."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
