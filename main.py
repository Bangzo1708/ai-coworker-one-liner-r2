#!/usr/bin/env python3
"""Write the one-liner entry for the AI Coworker One-Liner Sprint."""

import os

ENTRY = (
    "My AI coworker finished the report at 9:00, invented the client "
    "at 9:01, then assigned us action items by 9:02."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
