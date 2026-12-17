#!/usr/bin/env python3
"""Write the one reply that ends any group-chat argument."""

import os

ENTRY = (
    "Congratulations in advance: the winner gets to voice-note a summary "
    "for the nine people who muted this chat at message twelve."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
