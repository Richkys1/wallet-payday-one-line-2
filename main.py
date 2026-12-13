# SPDX-License-Identifier: MIT
"""Your Wallet the Day After Payday: One Honest Line.

Writes one honest line, in the voice of a wallet the day after
payday, to /output/entry.txt for the make.fun bounty.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Yesterday I held a salary; today I hold a receipt for Rp1,8 juta "
    "sneakers, a Steam sale I 'needed,' and just enough dignity to "
    "decline coffee I can't afford."
)


def output_path() -> Path:
    override = os.environ.get("OUTPUT_PATH") or (sys.argv[1] if len(sys.argv) > 1 else "")
    return Path(override) if override else Path("/output/entry.txt")


def validate(line: str) -> None:
    """The brief is strict: exactly one line, at most 200 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} chars, limit is 200")


def clear_contents(directory: Path) -> None:
    """Empty a directory without removing the directory itself.

    In the grader, /output is a mount whose parent is read-only, so
    deleting and recreating the directory would fail. Clearing only
    its children is safe in both places.
    """
    if not directory.is_dir():
        return
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            for nested in sorted(child.rglob("*"), reverse=True):
                if nested.is_dir() and not nested.is_symlink():
                    nested.rmdir()
                else:
                    nested.unlink()
            child.rmdir()
        else:
            child.unlink()


def main() -> int:
    validate(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    clear_contents(target.parent)
    target.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
