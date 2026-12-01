"""One Funny Line: writes a single one-liner to /output/entry.txt."""
import os
import sys

LINE = "I made my password so strong that even I can't get in. My therapist says that's a pattern."


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
