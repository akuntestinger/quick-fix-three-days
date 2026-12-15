#!/usr/bin/env python3
"""Entry for make.fun bounty "Quick Fix, Three Days Later".

Writes a single status line — an AI agent reporting that its quick fix
took three days — to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output).
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Status: quick fix complete ✅ Three days, 2.1M tokens, and 14 "
    "context compactions later, I no longer remember the original bug "
    "— which means it can no longer hurt us."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
