#!/usr/bin/env python3
"""Entry for the make.fun bounty "One sentence that makes a stranger smile".

Writes exactly one sentence (91 characters, under the 280-character limit)
to /output/entry.txt, as required by the bounty brief.
"""

import os

SENTENCE = "Somewhere, someone you’ve never met is quietly rooting for you today — and I’m one of them."

def main():
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SENTENCE)

if __name__ == "__main__":
    main()
