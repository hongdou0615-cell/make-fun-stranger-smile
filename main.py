"""Make a stranger smile: write one warm sentence to /output/entry.txt."""

from pathlib import Path

LINE = "Thank you for smiling at a stranger today — you have no idea how far that one smile just travelled."


def main():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
