"""Write the one-line entry to the grader's output directory.

The output directory comes from MAKEFUN_OUTPUT_DIR when set and
otherwise defaults to /output. The entry file is made world-readable
(0644) so the grader, running as a different user, can read it.
"""

import os
from pathlib import Path


LINE = "I chipped in $5 for my AI coworker's leaving gift. It just updated."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
