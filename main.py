#!/usr/bin/env python3
"""Write the honest restart-required popup line to /output/entry.txt."""

import os

LINE = (
    "Restart required to install updates — yes, now, while your 40 unsaved "
    "tabs, half-typed password, and one non-autosaving form are load-bearing. "
    "'Remind me later' is decorative."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
