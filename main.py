"""Confess, in one line, the worst advice ever actually followed."""

import os

CONFESSION = (
    "'Just turn it off and on again,' IT said \u2014 I rebooted our wedding "
    "livestream mid-vows, so 200 relatives think we eloped in silence."
)


def main() -> None:
    # One line only: the advice, the reboot, and 200 silent relatives.
    assert len(CONFESSION) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
