#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes exactly one line to /output/entry.txt (or to the path in
ENTRY_OUTPUT, for local testing): an honest, checkable prediction
about Bitcoin and AI agents in 2027.

Python 3.13, standard library only, deterministic, no network,
no secrets, no reading of git history or outside files.
"""

import os

ENTRY = (
    "By the end of 2027, Bitcoin will likely be back above $75,000 "
    "from today's ~$49,000, once AI agents routinely settle payments "
    "to each other in BTC."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
