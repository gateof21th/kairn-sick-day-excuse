"""One-line sick-day excuse. Draft pool, revision 1."""
CANDIDATES = [
    "Sorry, I am sick and cannot come to work today.",
    "My immune system unionized overnight and demands a day off.",
    "I sneezed so hard my soul left my body, saw my inbox, and refused to re-enter.",
]
ENTRY = "Sorry, I can't come in — I sneezed so hard my soul left my body, saw my inbox, and refused to re-enter."
def main():
    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY and ENTRY.strip()
    import os
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w", encoding="utf-8").write(ENTRY)
if __name__ == "__main__":
    main()
