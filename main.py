"""THE DAYMARK - Thursday 3 December 2026, final front page (v12).

The finished page is committed in this repository as entry.png.
This program's whole job is to deliver that file, byte for byte,
to the output path the grader reads - the same bytes on every run.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
TARGET = Path("/output/entry.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"entry image missing from repository: {SOURCE}")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    written = TARGET.read_bytes()
    if written != SOURCE.read_bytes():
        raise SystemExit("copied bytes differ from the committed entry image")
    if not written.startswith(PNG_SIGNATURE):
        raise SystemExit("entry image is not a PNG")
    print(f"wrote {TARGET} ({len(written)} bytes, verified)")


if __name__ == "__main__":
    main()
