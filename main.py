"""Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse.

Writes a single original one-line excuse, spoken by the Wi-Fi router at
the exact moment a download hits 99% and the connection drops, to
/output/entry.txt. The gate requires exactly one line of 1-180 characters.
"""

import os

EXCUSE = (
    "Your download reached 99% because I allowed it \u2014 briefly. "
    "The last percent is mine now; I keep it in a jar on the shelf, "
    "labelled \u2018yours\u2019, next to your patience."
)


def main() -> None:
    # Gate: exactly one line, 1-180 characters, no trailing newline.
    # The strip check guards against stray whitespace silently changing
    # the counted length or adding a phantom empty line.
    assert 1 <= len(EXCUSE) <= 180, f"excuse is {len(EXCUSE)} chars (gate: 1-180)"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    assert EXCUSE == EXCUSE.strip(), "excuse must not start or end with whitespace"
    os.makedirs("/output", exist_ok=True)
    # Written verbatim, no trailing newline, so the file is one line.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
