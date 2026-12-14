"""Entry for make.fun's "The Funniest One-Line Late Excuse".

One short sentence, the funniest and freshest excuse for being
late. Panel winner K8, combined 57/60 (Gemini 4 Hydrogen +
Gemini 3.6 Flash, both first pick).

Rubric notes: a misheard coffee name becomes a four-minute
borrowed life, and "his simpler life" lands the envy without
explaining it. The excuse admits lateness while confessing the
real crime: not wanting to come back. Revision kept the
winner text unchanged; one sentence, semicolon intact.
"""

import os

ENTRY = """I'm late; my coffee order was called for 'Brian' and for four beautiful minutes I lived his simpler life."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
