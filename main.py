"""Four Words, One Room: writes one line to /output/entry.txt."""

import os
import sys

LINE = (
    "Welcome lunch for the new hire, the guy he's replacing two seats down: "
    "\"So you're the one taking over his - oh. Oh, nobody told him yet.\""
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
