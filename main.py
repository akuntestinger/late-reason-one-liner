# SPDX-License-Identifier: MIT
"""Write the one-line entry for the make.fun bounty.

Bounty: One Line: The Funniest Reason You Are Running Late Today
Slug: u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c
"""

import os
import stat
from pathlib import Path

APOLOGY = "Sorry I'm late"
CULPRIT = "my Roomba dragged my left shoe under the couch"
ESCALATION = "got wedged there"
PUNCHLINE = "died still holding it hostage"

ENTRY = f"{APOLOGY} — {CULPRIT}, {ESCALATION}, and {PUNCHLINE}."


def validate_entry(entry: str) -> str:
    """Enforce the bounty gate: a single line of 1-200 characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return entry


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(validate_entry(ENTRY) + "\n", encoding="utf-8")
    output_path.chmod(
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH
    )  # 0o644


if __name__ == "__main__":
    main()
