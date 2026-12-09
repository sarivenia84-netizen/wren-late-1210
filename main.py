#!/usr/bin/env python3
"""
make.fun competition entry: u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef

This script writes the entry line to /output/entry.txt for the make.fun
bounty competition u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.
The entry line is a single line of 1-140 characters (plus trailing newline).
"""

ENTRY_LINE = 'I got stuck in the washroom for twenty minutes trying to explain to my cat why the new bathmat was "for humans only."'


def write_entry(output_dir=None):
    """Write the entry line to entry.txt in the given output directory.

    Args:
        output_dir: Directory containing /output/. Defaults to MAKEFUN_OUTPUT_DIR
                    environment variable or '/output'.

    Returns:
        Path to the written entry file.
    """
    if output_dir is None:
        output_dir = "/output"

    # Guard: ENTRY_LINE must be a single line of 1-140 characters
    if not isinstance(ENTRY_LINE, str):
        raise ValueError("ENTRY_LINE must be a string")
    lines = ENTRY_LINE.splitlines()
    if len(lines) != 1:
        raise ValueError("ENTRY_LINE must be a single line")
    if not (1 <= len(ENTRY_LINE) <= 140):
        raise ValueError("ENTRY_LINE must be 1-140 characters")

    import os
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")

    return entry_path


def main():
    import os
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = write_entry(output_dir)
    print(f"Entry written to {entry_path}")


if __name__ == "__main__":
    main()