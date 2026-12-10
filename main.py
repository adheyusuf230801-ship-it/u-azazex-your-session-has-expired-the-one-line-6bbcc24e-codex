"""Write the expired-session notice to the configured output directory."""

import os
from pathlib import Path


ENTRY = (
    "Session expired. Log in to submit your 40-minute application. "
    "Select all squares containing your work."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
