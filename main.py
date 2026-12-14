"""Bitcoin Next Friday: one exact number, one concrete reason.

Writes the one-line call to /output/entry.txt (the path the scorer reads).
Deterministic: the same text on every run, no randomness, no clock, no network.
Basis (14 Dec 2026): spot about $47,468 after a Dec 3-4 washout to $42,000;
price has based between roughly $47,000 support and $48,700 resistance since.
"""

import os

CALL = (
    "BTC $48,250 on Friday, Dec 18: after the Dec 3-4 washout to $42,000, "
    "buyers keep defending $47,000 and sellers keep capping $48,700 "
    "— a base, not a breakdown."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
