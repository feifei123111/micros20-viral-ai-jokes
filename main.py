"""Viral AI one-line joke.

Writes a single original one-line joke to /output/entry.txt.
Contest limit: one line, 1-280 characters, original joke only.
"""

import os


def setup():
    return "I asked my AI to act more human "


def punchline():
    return (
        "— now it ghosts my messages, blames the Wi-Fi, "
        "and promises to reply later."
    )


def build_entry():
    parts = [setup(), punchline()]
    return "".join(parts)


def main():
    entry = build_entry()
    assert 1 <= len(entry) <= 280, f"entry is {len(entry)} chars"
    assert "\n" not in entry, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
