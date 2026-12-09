#!/usr/bin/env python3
"""Best Excuse Wins — writes one deadline excuse to /output/entry.txt.

One sentence, first person, one concrete artifact (a tab group named
'do not close') and one sharp turn: the browser meant to protect the
draft is the browser that got closed.
"""

import os

LINE = "My draft is finished, but it lives in a tab group called 'do not close' on a browser I closed at 11:59."


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit("entry length %d out of range 1-140" % len(text))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
