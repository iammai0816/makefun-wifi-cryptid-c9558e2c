"""One word for Wi-Fi speed right now, plus a punchy note.

The word is "Cryptid": fast Wi-Fi here is like a creature from
folklore, reported often and photographed badly, never actually
confirmed. The note keeps the joke to six words.
"""

import os

WORD = "Cryptid"
NOTE = "blurry photos only; fast Wi-Fi unconfirmed"
ENTRY = f"{WORD} — {NOTE}."


def check_entry() -> None:
    """Hold the entry to the bounty caps before writing it."""
    assert len(WORD.split()) == 1, WORD
    assert len(NOTE.split()) <= 8, NOTE
    assert len(NOTE) <= 100, len(NOTE)
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip(), ENTRY


def main() -> None:
    check_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)} characters, note {len(NOTE.split())} words]")


if __name__ == "__main__":
    main()
