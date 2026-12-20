"""Mom Just Learned to Text: The One-Liner — make.fun entry.

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt and prints it.
"""

import os

ENTRY = "MOM HERE. WHY IS IT CORRECTING 'dinner' TO 'dinosaur'? ANYWAY, DINOSAUR IS AT 6. DON'T BE LATE. LOVE MOM"
MAX_CHARS = 120


def check_entry(entry=ENTRY):
    """Assert the entry satisfies the contest gate: one line, at most 120 chars."""
    assert entry, "entry must not be empty"
    assert entry == entry.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be exactly one line"
    assert len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars, limit is {MAX_CHARS}"
    return entry


def main():
    check_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
