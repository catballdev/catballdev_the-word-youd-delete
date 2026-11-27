#!/usr/bin/env python3
"""Write the dictionary deletion entry to the output directory.

Reads the entry text from line.txt (located next to this script) and writes
it verbatim to entry.txt in the configured output directory. The output
directory honours the MAKEFUN_OUTPUT_DIR environment variable (default: /output).
Written files are world-readable (mode 0644). The program is deterministic:
identical input always produces identical output bytes.
"""

import os
import pathlib


def main() -> None:
    # Read the entry text from line.txt (same directory as this script)
    script_dir = pathlib.Path(__file__).parent
    line_txt = script_dir / "line.txt"

    with open(line_txt, "rb") as f:
        content = f.read()

    # Determine output directory from env or default to /output
    output_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write entry.txt with world-readable permissions
    entry_txt = output_dir / "entry.txt"
    with open(entry_txt, "wb") as f:
        f.write(content)

    # Set mode 0644 (world-readable)
    os.chmod(entry_txt, 0o644)


if __name__ == "__main__":
    main()