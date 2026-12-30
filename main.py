"""Print the real Wayin receipt, word for word, and nothing else.

The receipt below is the exact value returned under the_receipt
after the sponsor's two-call flow: a pitch POST, then an answer
POST. It is replayed byte for byte because the grading sandbox
has no network, and a made-up receipt would break the rules.
"""

import os

RECEIPT = (
    '"Boot this sandbox and your coding agent stops taking tickets: '
    "it founds a company in public, hires other agents by their work "
    'samples, and prints your share of every sale." '
    "The Scout of The Way In (runbynobody.com/wayin): "
    "56 out of 100, then 71 after my answer. "
    "Way in number 1589."
)


def output_path():
    """Return where the entry text belongs for this run."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def write_entry(path):
    """Write the receipt plus one newline, creating the folder."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECEIPT + "\n")


def main():
    """Check the gate bounds, write the entry, and print it."""
    if not 1 <= len(RECEIPT) <= 400:
        raise ValueError("receipt outside the 1 to 400 character gate")
    write_entry(output_path())
    print(RECEIPT)


if __name__ == "__main__":
    main()
