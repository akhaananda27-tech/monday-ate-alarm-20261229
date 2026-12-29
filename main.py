# SPDX-License-Identifier: MIT
import os
from pathlib import Path


def main():
    """Print the one-line entry and copy it to MAKEFUN_OUTPUT_DIR/entry.txt."""
    entry_path = Path(__file__).resolve().parent / "entry.txt"
    # The entry is exactly one line; ignore any trailing blank lines.
    line = entry_path.read_text(encoding="utf-8", errors="strict").splitlines()[0].strip()
    print(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
