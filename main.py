"""THE DAYMARK - Thursday 3 December 2026, final front page (v7).

The finished page is committed in this repository as entry.png.
This program's whole job is to deliver that file, byte for byte,
to the output path the grader reads - the same bytes on every run.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
TARGET = Path("/output/entry.png")


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"entry image missing from repository: {SOURCE}")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({TARGET.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
