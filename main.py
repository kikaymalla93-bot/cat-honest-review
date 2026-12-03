"""Cat's Honest Review — one-line entry.

Writes a single funny line in the voice of a cat reviewing its human
as a landlord: the heated laptop bed, the ankle supply under the duvet,
and the unforgivable 3am zoomies curfew. The line goes to
/output/entry.txt and is printed.

The bounty gate requires the output file to be UTF-8 text of 1 to 120
characters, not only white space, and a single line: this module
validates the entry against exactly those limits before writing it,
so a bad entry fails loudly here instead of silently failing the gate
on the grader. The entry line itself is fixed — the comedy comes from
the cat, not from the program.
"""

import os

ENTRY = (
    "Four stars: excellent heated laptop bed, generous ankle supply "
    "under the duvet, but the 3am zoomies curfew must go."
)


def validate_entry(text: str) -> str:
    """Check the entry against the bounty gate before writing it.

    The gate requires 1-120 UTF-8 characters, not only white space,
    and a single line. Raises ValueError with a clear reason otherwise.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry is {len(text)} characters, must be 1-120")
    text.encode("utf-8")  # fail loudly if the text is not valid UTF-8
    return text


def write_entry(entry: str) -> str:
    """Write the validated entry to /output/entry.txt.

    Falls back to a local output/entry.txt when /output is not
    writable (e.g. running outside the grading sandbox). Returns
    the path that was written.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry)
    return path


def main() -> None:
    entry = validate_entry(ENTRY)
    path = write_entry(entry)
    print(entry)
    print(f"Wrote {len(entry)} characters to {path}")


if __name__ == "__main__":
    main()
