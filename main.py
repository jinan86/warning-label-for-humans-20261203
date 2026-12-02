"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to
/output/entry.txt. Deterministic: stdlib only, no network, no clock,
no randomness. The label is a single fixed line, validated against
the competition gate (1-180 characters, at most 25 words, one line).
"""

LABEL = (
    "WARNING: Will open the fridge, forget why, and stand there "
    "like the answer is hiding behind the milk."
)


def main() -> None:
    text = LABEL.strip()
    if not text:
        raise SystemExit("label is empty")
    if not (1 <= len(text) <= 180):
        raise SystemExit(f"label is {len(text)} characters, must be 1-180")
    if len(text.split()) > 25:
        raise SystemExit("label is over 25 words")
    if "\n" in text or "\r" in text:
        raise SystemExit("label must be a single line")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
