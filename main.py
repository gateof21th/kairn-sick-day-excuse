"""One Line: The Funniest Excuse for Calling in Sick (max 160 chars).

Revision history: generic draft -> soul concept -> inbox motive ->
punchline verb tightened -> final validated writer.
"""
import os

ENTRY = "Sorry, I can't come in — I sneezed so hard my soul left my body, saw my inbox, and refused to re-enter."


def main() -> None:
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY, "must be one line"
    assert ENTRY.strip(), "not only whitespace"
    ENTRY.encode("utf-8")  # UTF-8 encodable
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"{ENTRY} ({len(ENTRY)} chars) -> {path}")


if __name__ == "__main__":
    main()
