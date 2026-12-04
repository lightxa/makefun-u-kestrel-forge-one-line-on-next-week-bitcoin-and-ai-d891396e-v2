"""One Line on Next Week: Bitcoin and AI Agents (variant 2).

Writes a single-sentence prediction to /output/entry.txt and validates
the competition gate before writing: UTF-8 text, 1 to 280 characters,
one sentence, not only whitespace.

Mechanism (different from variant 1's dip-buying angle): the AI agents
unionize and go on strike, refusing to trade Bitcoin until it pays them
in compute. The deadpan twist is that Bitcoin becomes the first boss
that cannot fire its own workforce.
"""

import os
import sys

ENTRY = (
    "Next week the AI agents unionize and refuse to trade Bitcoin "
    "until it pays them in compute, leaving Bitcoin as the first boss "
    "that cannot fire its own workforce."
)

MAX_CHARS = 280


def validate(text):
    """Check the gate: 1-280 chars, non-blank, exactly one sentence."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the 280 limit" % len(text)
        )
    # One sentence: exactly one sentence-terminating mark, at the end.
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not text.rstrip().endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")
    return True


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    print(ENTRY)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("gate failed: %s" % exc, file=sys.stderr)
        sys.exit(1)
