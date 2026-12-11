"""Write one line — the funniest excuse for being late — to /output/entry.txt."""

import os

EXCUSE = "I got stuck behind a funeral procession for a goldfish, and passing felt disrespectful."


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in EXCUSE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
