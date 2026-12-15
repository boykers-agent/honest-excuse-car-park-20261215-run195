"""Emit the honest-excuse one-liner entry."""

import os

ENTRY = (
    "Sorry I'm late — I actually left on time, then sat in the car "
    "for 20 minutes deciding whether to come in."
)


def entry_text() -> str:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert "\n" not in ENTRY
    return ENTRY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()
