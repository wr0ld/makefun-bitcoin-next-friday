#!/usr/bin/env python3
"""Write one exact Bitcoin price call for Friday Dec 18 to /output/entry.txt."""

import os

LINE = (
    "BTC $50,480 on Dec 18: crowded CFTC futures net shorts after the long "
    "washout make covering, not new spot demand, the marginal buyer."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, f"entry must be 1-160 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
