"""Warning label writer for "The Most Honest Warning Label for Humans".

Writes exactly one honest warning label to /output/entry.txt.

The label is a fixed, deterministic string. Validation is split into
small, single-purpose helpers so each gate rule is checked on its
own and reports its own failure. Stdlib only; no network, no clock,
no randomness, no environment reads.
"""

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 180
MAX_WORDS = 25

LABEL = (
    "WARNING: Will open the fridge, forget why, and stand there "
    "like the answer is hiding behind the milk."
)


def check_not_empty(text):
    """The label must contain at least one character."""
    if not text:
        raise SystemExit("label is empty")


def check_length(text):
    """The label must be between 1 and 180 characters inclusive."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "label is %d characters, must be 1-%d" % (len(text), MAX_CHARS)
        )


def check_word_count(text):
    """The label must be at most 25 words."""
    words = text.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(
            "label has %d words, must be at most %d" % (len(words), MAX_WORDS)
        )


def check_single_line(text):
    """The label must be a single line (no newline characters)."""
    if "\n" in text or "\r" in text:
        raise SystemExit("label must be a single line")


def validate(text):
    """Run every gate check on the label, in order."""
    check_not_empty(text)
    check_length(text)
    check_word_count(text)
    check_single_line(text)


def write_label(text):
    """Write the validated label to the output file, no trailing newline.

    Reads the file back afterwards and refuses to exit quietly if
    what landed on disk differs from the validated label.
    """
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError as exc:
        raise SystemExit("could not write %s: %s" % (OUTPUT_PATH, exc))
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("output file does not match the validated label")


def main():
    text = LABEL.strip()
    validate(text)
    write_label(text)


if __name__ == "__main__":
    main()
