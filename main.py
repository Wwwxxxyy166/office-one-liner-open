"""Entry for the make.fun bounty "The Office One-Liner Open".

This script does exactly one thing: it writes the entry line to
/output/entry.txt so the bounty runner can collect it.
"""

from pathlib import Path

# The entry line, exactly as submitted to the bounty.
LINE = "Our office has an open-door policy, which mostly means everyone can see me pretending to work."

# The output folder and file the bounty runner reads.
OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    # Make the output folder if it does not exist yet.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    # Write the line on its own: no trailing newline, nothing else added.
    OUTPUT_FILE.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
