"""One Sentence That Fixes Coding Agents.

A single system-prompt line for AI coding agents: before reporting any
fix as done, run the project's own tests and paste the command with its
passing output -- closing the verification loop agents otherwise skip.
"""

import os
import sys

LINE = "Before you report any fix as done, run the project's own tests and paste the command with its passing output; if you did not run them, say so in your first sentence."

if not 1 <= len(LINE) <= 200:
    # The gate refuses entry.txt outside 1-200 characters, so fail loudly
    # here instead of shipping a line the judge never sees.
    sys.exit("line must be 1-200 characters")


def main():
    """Write the one-line entry to the kit output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
