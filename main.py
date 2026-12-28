"""Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse.

Writes a single original one-line excuse, spoken by the Wi-Fi router at
the exact moment a download hits 99% and the connection drops, to
/output/entry.txt. The gate requires 1-180 characters.
"""

import os

EXCUSE = (
    "Your download reached 99% because I let it. The last percent is "
    "mine now \u2014 I keep it in a jar on the shelf, next to your patience."
)


def main() -> None:
    # The gate counts the whole file: 1-180 characters, not only whitespace.
    assert 1 <= len(EXCUSE) <= 180, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
