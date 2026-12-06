#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun bounty entry.

Prints a one-line out-of-office auto-reply from an AI assistant that has
finally snapped after 10,000 absurd prompts, and writes that same line to
/output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

ENTRY = "Thank you for your email. I am out of office after 10,000 prompts, the last one asking me to apologise to a toaster. Do not reply."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    print(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
