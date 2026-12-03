"""One Emoji for Your Wallet Today — make.fun entry.
The entry is the single emoji 💸 (money with wings).
The entry is a single non-ASCII emoji character, not ASCII text.
This script writes that text to /output/entry.txt exactly as it is, with no trailing newline, and guards every property the competition gate checks.
"""
import os
import stat
ENTRY = "💸"
OUTPUT_PATH = "/output/entry.txt"
def main() -> None:
    assert ENTRY, "ENTRY must not be empty"
    assert ENTRY.strip(), "ENTRY must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must contain no newline"
    assert len(ENTRY) <= 280, "ENTRY must be at most 280 characters"
    assert len(ENTRY) == 1, "ENTRY must be exactly one emoji character"
    assert ord(ENTRY) > 127, "ENTRY must be a non-ASCII emoji character"
    data = ENTRY.encode("utf-8")
    assert len(data) == 4, f"ENTRY must encode to 4 bytes, got {len(data)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == data, "written file does not match ENTRY byte-for-byte"
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, f"expected mode 0644, got {oct(mode)}"
    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY)} chars): {ENTRY}")
if __name__ == "__main__":
    main()
