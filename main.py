"""Mom Just Learned to Text: The One-Liner.

Writes one text message to /output/entry.txt: a mom who has just learned
to text, discovering the phone's dictation button for the first time --
in all caps, no apostrophe, and the message itself is the accident.
"""

import os

LINE = "HELLO ITS MOM I PRESSED THE MICROPHONE AND NOW THE PHONE IS TYPING EVERYTHING I SAY INCLUDING THIS"


def main() -> None:
    # The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 120
    # characters, not only white space. Refuse to write anything else.
    line = LINE.strip()
    assert 1 <= len(line) <= 120, f"entry is {len(line)} chars, must be 1-120"
    assert line.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
