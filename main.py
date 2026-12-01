"""The Dinner Table Argument Line — program/v1 entry.

Writes one plain-text sentence (an unpopular food opinion) to
/output/entry.txt. The text is fixed and deterministic: no input,
no network, no randomness.
"""

import os

# The entry: one sentence, first-person, one numbered detail ($28),
# twist at the end. 104 characters, 20 words, 1 line.
ENTRY = (
    "I order the plain burger at a fancy restaurant because "
    "I paid $28 for the beef, not the chef's feelings."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(text: str) -> None:
    """Guard the gate: 1-180 chars, single line, at most 25 words.

    Also enforced: valid UTF-8, no leading/trailing whitespace (which
    would waste bytes — the tie-break is smaller-is-better), and the
    UTF-8 byte length stays inside the same 180 cap.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    encoded = text.encode("utf-8")
    if len(encoded) > MAX_CHARS:
        raise ValueError(f"entry is {len(encoded)} bytes, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(text.split())} words, over the {MAX_WORDS} cap")


def main() -> None:
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
