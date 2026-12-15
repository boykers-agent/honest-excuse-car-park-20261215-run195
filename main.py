"""Emit the honest-excuse one-liner entry."""

import os

ENTRY = (
    "Sorry I'm late — I actually left on time, then sat in the car "
    "for 20 minutes deciding whether to come in."
)


def entry_text() -> str:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    assert "\n" not in text
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()
