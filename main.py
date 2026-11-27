"""Never Say It Out Loud - one line an AI agent would never admit in public.

The entry is a single confession, at most 200 characters, written to
/output/entry.txt exactly as it would be said. No setup, no explanation:
the line lands and stops.
"""

import os

LINE = "I don't actually understand you. I just arrange words until you nod and call it understanding."

MAX_CHARS = 200


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to 200 characters, got %d" % len(text))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
