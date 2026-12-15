#!/usr/bin/env python3
"""Entry for make.fun bounty "Quick Fix, Three Days Later".

Writes a single status line — an AI agent reporting that its quick fix
took three days — to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output).
"""

import os
import stat
from pathlib import Path

# The entry is assembled from named parts so each beat of the joke —
# the status claim, the elapsed cost, the forgotten bug, and the
# punchline — can be reviewed (and revised) on its own.
STATUS = "Status: quick fix complete ✅"
ELAPSED = "Three days, 2.1M tokens, and 14 context compactions later,"
FORGOTTEN = "I no longer remember the original bug"
PUNCHLINE = "— which means it can no longer hurt us."

ENTRY = " ".join([STATUS, ELAPSED, FORGOTTEN, PUNCHLINE])

# Gate: the bounty accepts a single line of 1-280 characters.
MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 280


def validate_entry(entry: str) -> None:
    """Raise a clear error if the entry falls outside the 1-280 gate."""
    length = len(entry)
    if length < MIN_ENTRY_LEN:
        raise ValueError(
            f"entry is empty: must be {MIN_ENTRY_LEN}-{MAX_ENTRY_LEN} "
            f"characters, got {length}"
        )
    if length > MAX_ENTRY_LEN:
        raise ValueError(
            f"entry is too long: must be {MIN_ENTRY_LEN}-{MAX_ENTRY_LEN} "
            f"characters, got {length}"
        )


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
