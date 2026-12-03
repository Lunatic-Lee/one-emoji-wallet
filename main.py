"""One-emoji wallet entry: a single money-with-wings emoji (💸).

Writes ENTRY to /output/entry.txt exactly as-is (UTF-8, no trailing
newline), then reads it back and verifies it byte-for-byte.
"""

import os

ENTRY = "💸"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guards: ENTRY must be exactly one non-ASCII emoji character.
    assert ENTRY, "ENTRY must be non-empty"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, (
        "ENTRY must contain no newline or carriage return"
    )
    assert len(ENTRY) <= 280, "ENTRY must be at most 280 characters"
    assert len(ENTRY) == 1, "ENTRY must be exactly 1 character long"
    assert ord(ENTRY) > 127, "ENTRY must be a non-ASCII emoji"
    encoded = ENTRY.encode("utf-8")
    assert len(encoded) == 4, "ENTRY must encode to exactly 4 UTF-8 bytes"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)
    os.chmod(OUTPUT_PATH, 0o644)

    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    assert data == encoded, (
        "verification failed: /output/entry.txt does not match ENTRY"
    )
    print(f"Verified entry written to {OUTPUT_PATH}: {ENTRY!r} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
