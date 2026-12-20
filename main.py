"""One Line: The Funniest Excuse for Calling in Sick (max 160 chars).

Revision notes: the soul/inbox gag was solid but ended flat, so the
punchline now escalates one beat further (the soul files for PTO).
Validation was also pulled out of main() into its own function so the
spec checks (1-160 chars, single line, UTF-8) read as one contract.
"""
import os

MAX_CHARS = 160

ENTRY = (
    "Sorry, I can't come in — I sneezed so hard my soul left my body, "
    "saw my inbox, refused to re-enter, and filed for PTO."
)


def validate_entry(entry: str) -> str:
    """Return `entry` unchanged if it meets the spec, else raise."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in entry):
        raise ValueError("entry must be one line with no control characters")
    if entry != entry.strip() or not entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    entry.encode("utf-8")  # must be UTF-8 encodable
    return entry


def write_entry(entry: str) -> str:
    """Write `entry` to /output/entry.txt, falling back to ./output/."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(entry)
            # Read back so a truncated/partial write can't pass silently.
            with open(path, encoding="utf-8", newline="") as f:
                if f.read() != entry:
                    raise OSError(f"read-back mismatch for {path}")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    entry = validate_entry(ENTRY)
    path = write_entry(entry)
    print(f"{entry} ({len(entry)} chars) -> {path}")


if __name__ == "__main__":
    main()
