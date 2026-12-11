"""One line about the moment a phone dies at 1% battery."""

import os
from pathlib import Path

LINE = (
    "At 1%, I dimmed my screen so far to save power that I couldn't "
    "read the 'plug in now' warning — I had outsmarted myself in the dark."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    os.chmod(out_dir / "entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
