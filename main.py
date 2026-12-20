#!/usr/bin/env python3
"""Write one funny sentence: the backup plan for when the Wi-Fi dies completely.

The joke escalates in four steps, each one a little more desperate than the
last: reboot the router, negotiate with the neighbour's cat, recruit pigeons
for email, then move into the library while pretending it was intentional.
"""

import os

LINE = (
    "When the Wi-Fi dies completely, I'll reboot the router, negotiate "
    "hotspot access with the neighbour's cat, train pigeons to deliver "
    "my emails, and move into the library while insisting this was "
    "always the plan."
)


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
