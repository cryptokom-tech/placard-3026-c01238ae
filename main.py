import os
import sys

PLACARD = "Kitchen tongs, 2026, clicked twice by every owner upon being picked up, although no recipe requested the test and the tongs were already known to work."


def main() -> int:
    text = PLACARD.strip()
    if not text or len(text) > 280 or "\n" in text or "\r" in text:
        return 1
    if not text.endswith(".") or text.count(".") != 1:
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
